"""Render two short reproducible audiovisual-free lessons from the regression data."""
from pathlib import Path
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_one(path, design, y, flags, optimum, mode):
    fig, ax = plt.subplots(figsize=(12, 6.75), dpi=100, facecolor="#102f28")
    fig.subplots_adjust(left=.11, right=.93, top=.86, bottom=.14)
    ax.set_facecolor("#163b33")
    ax.tick_params(colors="#e2efe8")
    ax.grid(alpha=.21)
    for spine in ax.spines.values():
        spine.set_color("#829a91")
    colors = ("#69d3b0", "#e9c97e", "#89bced")
    for split, (name, color) in enumerate(zip(("Train", "Validation", "Test"), colors)):
        mask = flags == split
        ax.scatter(design[mask, 1], y[mask], c=color, s=18, alpha=.64, label=name)
    ax.legend(loc="upper left", facecolor="#163b33", labelcolor="white", framealpha=.8)
    span = np.linspace(design[:, 1].min(), design[:, 1].max(), 100)
    active, = ax.plot(span, np.zeros_like(span), color="#f3e0a4", linewidth=2.9)
    train = flags == 0
    test = flags == 2
    if mode == "fit":
        ax.set_title("Fit: update parameters using the training split", loc="left", color="#f3e0a4", fontsize=18)
    else:
        ax.set_title("Evaluate: freeze the model before measuring test error", loc="left", color="#f3e0a4", fontsize=18)
    ax.set_xlabel("BMI standardized using training statistics", color="#e2efe8")
    ax.set_ylabel("Target in original dataset units", color="#e2efe8")
    ax.set_ylim(min(0, y.min()-15), y.max()+35)
    detail = fig.text(.11,.04,"",color="#f3e0a4",fontsize=13,family="monospace")
    residual_artists = []
    if mode != "fit":
        indices = np.flatnonzero(test)[::max(1, test.sum()//18)][:18]
        for idx in indices:
            artist, = ax.plot([],[],color="#b1d7fa",alpha=.65,lw=1.4)
            residual_artists.append((idx,artist))
    command = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1200x675",
               "-framerate","12","-i","-","-vf","pad=ceil(iw/2)*2:ceil(ih/2)*2","-an",
               "-c:v","libvpx-vp9","-b:v","0","-crf","27","-threads","2","-pix_fmt","yuv420p",str(path)]
    parameters = np.array([y[train].mean(),0.0])
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for frame in range(96):
            if mode == "fit":
                step = max(0,min(24,(frame-8)//3))
                if frame > 8 and (frame-8) % 3 == 0 and step <= 24 and frame <= 80:
                    parameters -= .12 * (2/np.count_nonzero(train)) * design[train].T @ (design[train]@parameters-y[train])
                error = np.mean((design[train] @ parameters-y[train])**2)
                message = f"Step {step:2d}  |  Train MSE {error:7.1f}  |  Test split is not used for fitting"
            else:
                parameters = optimum
                show = max(0,min(len(residual_artists),(frame-12)//3))
                for j,(idx,artist) in enumerate(residual_artists):
                    x = design[idx,1]
                    artist.set_data([x,x],[y[idx],design[idx] @ optimum] if j < show else [np.nan,np.nan])
                error = np.mean((design[test] @ optimum-y[test])**2)
                message = f"Fixed model  |  Test MSE {error:7.1f}  |  {np.count_nonzero(test)} held-out rows"
            active.set_ydata(parameters[0]+parameters[1]*span)
            detail.set_text(message)
            fig.canvas.draw()
            encoder.stdin.write(fig.canvas.buffer_rgba())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Video encoding failed")
    plt.close(fig)


def make_videos(folder: Path, regression):
    folder.mkdir(parents=True, exist_ok=True)
    data = np.asarray(regression["x"])
    target = np.asarray(regression["y"])
    flags = np.asarray(regression["split"])
    feature = 2
    mean = regression["multivariate"]["mean"][feature]
    scale = regression["multivariate"]["scale"][feature]
    design = np.column_stack((np.ones(len(data)), (data[:,feature]-mean)/scale))
    optimum = np.linalg.lstsq(design[flags==0],target[flags==0],rcond=None)[0]
    files = [folder/"ch2-fit.webm",folder/"ch2-evaluate.webm"]
    for path, mode in zip(files, ("fit","evaluate")):
        render_one(path,design,target,flags,optimum,mode)
    return files
