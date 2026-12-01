importScripts('engine.js');onmessage=e=>{try{postMessage({result:PrintEngine.trace(new Uint8ClampedArray(e.data.buffer),e.data.w,e.data.h,e.data.opt)})}catch(err){postMessage({error:err.message})}};
