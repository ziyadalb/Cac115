// Forced in with -include during tracing only: makes cout flush on every <<,
// so the tracer can read the program's output after each step.
#include <iostream>
struct TraceUnbuf { TraceUnbuf() { std::cout.setf(std::ios::unitbuf); } };
static TraceUnbuf trace_unbuf_instance;
