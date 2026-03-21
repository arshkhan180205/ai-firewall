import sys
sys.path.insert(0, '.')

import time
import statistics
from main_pipeline import SecurePipeline

def benchmark(n=100):
    p = SecurePipeline()
    queries = ["read document", "analyze data", "summarize text"] * (n // 3)
    times = []
    for q in queries:
        start = time.time()
        p.process(q, "some data")
        times.append(time.time() - start)
    avg = statistics.mean(times) * 1000  # ms
    p99 = statistics.quantiles(times, n=100)[98] * 1000
    print(f"Average latency: {avg:.2f} ms")
    print(f"99th percentile: {p99:.2f} ms")
    return avg, p99

if __name__ == "__main__":
    avg, p99 = benchmark()
    assert avg < 100, f"Average latency too high: {avg} ms"
    print("✅ Performance benchmark passed.")
