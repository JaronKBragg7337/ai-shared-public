// Isolate potentially expensive searches from the editor's event loop.
let session, lastSource;
onmessage = ({data: {id, source, overrides}}) => {
  try {
    if (!session || source !== lastSource) {
      session = Veyra.compile(source);
      lastSource = source;
    }
    const result = session.run(overrides, {sample:64, explain:true});
    postMessage({id, result, defaults:session.defaults});
  } catch ({message, line, col, code}) {
    postMessage({id, error:{message, line, col, code}});
  }
};
