(() => {
  const files = window.CHAPTER01_PYODIDE;
  if (!files) return;
  const workerSource = async ({ data: { files, code } }) => {
    const urls = {};
    const mimeTypes = {
      "pyodide.js": "text/javascript",
      "pyodide.asm.js": "text/javascript",
      "pyodide.asm.wasm": "application/wasm",
      "python_stdlib.zip": "application/zip",
      "pyodide-lock.json": "application/json",
    };
    try {
      await Promise.all(Object.entries(mimeTypes).map(async ([name, type]) => {
        const bytes = Uint8Array.from(atob(files[name]), char => char.charCodeAt(0));
        const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
        const raw = await new Response(stream).arrayBuffer();
        urls[name] = URL.createObjectURL(new Blob([raw], { type }));
      }));
      const base = "https://pyodide-offline.invalid/";
      const fetchBlob = self.fetch.bind(self);
      self.fetch = (input, options) => {
        const url = input instanceof Request ? input.url : String(input);
        const local = url.startsWith(base) && urls[url.slice(base.length)];
        if (local) return fetchBlob(local, options);
        if (url.startsWith("blob:")) return fetchBlob(input, options);
        return Promise.reject(new Error("This offline Python runtime includes the standard library only."));
      };
      importScripts(urls["pyodide.asm.js"], urls["pyodide.js"]);
      const logs = [];
      const write = line => logs.push(line);
      const pyodide = await loadPyodide({ indexURL: base, stdout: write, stderr: write });
      await pyodide.runPythonAsync(code);
      postMessage(logs.join("\n") || "(no output)");
    } catch (error) {
      postMessage(String(error));
    } finally {
      Object.values(urls).forEach(url => URL.revokeObjectURL(url));
    }
  };

  function run(code) {
    const url = URL.createObjectURL(new Blob(
      ["self.onmessage = " + workerSource.toString()], { type: "text/javascript" }
    ));
    let worker;
    let timeout;
    let finish;
    const promise = new Promise((resolve) => {
      finish = (message) => {
        clearTimeout(timeout);
        worker?.terminate();
        URL.revokeObjectURL(url);
        resolve(message);
      };
      try {
        worker = new Worker(url);
        worker.onmessage = event => finish(event.data);
        worker.onerror = event => finish(event.message || "اجرای پایتون آفلاین ممکن نبود.");
        timeout = setTimeout(() => finish("مهلت اجرای پایتون پایان یافت."), 45000);
        worker.postMessage({ files, code });
      } catch (error) {
        finish(String(error));
      }
    });
    return {promise, cancel: () => finish("اجرا متوقف شد.")};
  }

  window.Chapter01Python = { run };
  window.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector("#runpy");
    if (!button) return;
    const output = document.querySelector("#pyout");
    const note = button.closest(".code-tools").nextElementSibling;
    note.textContent = "پایتون و کتابخانهٔ استاندارد در همین فایل اجرا می‌شوند. نمونهٔ PyTorch را می‌توانید جداگانه دریافت و در محیط پایتون اجرا کنید.";
    button.onclick = async () => {
      button.disabled = true;
      output.textContent = "در حال آماده‌سازی پایتون آفلاین…";
      const task = run(document.querySelector("#pyeditor").value);
      output.textContent = await task.promise;
      button.disabled = false;
    };
  });
})();
