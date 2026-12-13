/* Numerical operations shared by the Chapter 01 neural experiments. */
(() => {
    'use strict';
    const activations = {
        step: x => Number(x >= 0),
        linear: x => x,
        relu: x => Math.max(0, x),
        sigmoid: x => 1 / (1 + Math.exp(-x)),
        tanh: Math.tanh,
    };

    const sum = xs => xs.reduce((a,b) => a+b, 0);
    const dot = (a,b) => sum(a.map((x,i) => x*b[i]));
    const lerp = (a,b,t) => a + (b-a)*t;
    const clamp = (x,lo,hi) => Math.min(hi,Math.max(lo,x));
    const format = (x, places = 3) => Number(x.toFixed(places)).toString();
    const sequence = (n, fn) => Array.from({length: n}, (_,i) => fn(i));
    const softmax = a => {
        const top = Math.max(...a), e = a.map(x => Math.exp(x-top)), total = sum(e);
        return e.map(x => x/total);
    };
    const argmax = a => a.reduce((best,x,i) => x > a[best] ? i : best, 0);
    const parameterCounts = sizes => sizes.slice(1).map((out,i) => [sizes[i]*out, out]);

    const kernels = {
        identity: [[0,0,0],[0,1,0],[0,0,0]],
        blur: [[1,1,1],[1,1,1],[1,1,1]].map(row => row.map(x=>x/9)),
        sobelX: [[-1,0,1],[-2,0,2],[-1,0,1]],
        sobelY: [[-1,-2,-1],[0,0,0],[1,2,1]],
        laplace: [[0,1,0],[1,-4,1],[0,1,0]],
        sharpen: [[0,-1,0],[-1,5,-1],[0,-1,0]],
    };

    function matrix(rows,cols,fn) {
        return sequence(rows, y => sequence(cols, x => fn(y,x)));
    }

    function correlate(a,kernel,stride,pad) {
        const kh = kernel.length, kw = kernel[0].length;
        const oh = Math.floor((a.length+2*pad-kh)/stride)+1;
        const ow = Math.floor((a[0].length+2*pad-kw)/stride)+1;
        return matrix(oh,ow,(y,x) => sum(kernel.map((row,j) =>
            sum(row.map((v,i) => v * (a[y*stride+j-pad]?.[x*stride+i-pad] ?? 0))))));
    }

    function pool(a,size,stride,mode) {
        const oh = Math.floor((a.length-size)/stride)+1;
        const ow = Math.floor((a[0].length-size)/stride)+1;
        return matrix(oh,ow,(y,x) => {
            const block = matrix(size,size,(j,i) => a[y*stride+j][x*stride+i]).flat();
            return mode === 'max' ? Math.max(...block) : sum(block)/block.length;
        });
    }

    function forward(model,pixels) {
        let cur = Array.from(pixels, p => p/255);
        const layers = model.layers.map((layer,i) => {
            const z = layer.w.map((w,j) => dot(w,cur)+layer.b[j]);
            cur = i === model.layers.length-1 ? z : z.map(activations.relu);
            return {z, values:cur};
        });
        return {layers, probabilities:softmax(cur)};
    }

    const xor = (x,y) => Math.max(0,x+y)-2*Math.max(0,x+y-1);
    const xorPoints = [[0,0,0],[1,0,1],[0,1,1],[1,1,0]];

    function chain(w,v,x,target) {
        const a = activations.tanh(w*x), out = v*a, loss = .5*(out-target)**2;
        return {a,out,loss,dw:(out-target)*v*(1-a*a)*x,dv:(out-target)*a};
    }

    function train(w,v,x,target,rate,steps) {
        const history = [];
        for (let i=0; i<=steps; i++) {
            const result = chain(w,v,x,target);
            history.push({step:i,w,v,...result});
            if (i<steps) {
                w -= rate*result.dw;
                v -= rate*result.dv;
            }
        }
        return history;
    }

    window.NWMath = {
        activations,sum,dot,lerp,clamp,format,sequence,softmax,argmax,parameterCounts,
        matrix,kernels,correlate,pool,forward,xor,xorPoints,chain,train,
    };
})();
