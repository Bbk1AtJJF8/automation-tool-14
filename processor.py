import functools
import itertools
import multiprocessing

class BatchProcessor:
    def __init__(self, chunk_size=1024):
        self.chunk_size = chunk_size
        self.memo = {}

    @staticmethod
    def _heavy_compute(data):
        return sum(x * x for x in data if x % 2 == 0)

    def process_stream(self, data_stream):
        """Parallelized chunk processing with memoization cache."""
        pool = multiprocessing.Pool(processes=multiprocessing.cpu_count())
        
        def chunker(iterable, size):
            it = iter(iterable)
            while True:
                chunk = list(itertools.islice(it, size))
                if not chunk:
                    break
                yield tuple(chunk)

        results = []
        for chunk in chunker(data_stream, self.chunk_size):
            if chunk in self.memo:
                results.append(self.memo[chunk])
                continue
            
            res = pool.apply(self._heavy_compute, (chunk,))
            self.memo[chunk] = res
            results.append(res)
            
        pool.close()
        pool.join()
        return results

    def clear_cache(self):
        self.memo.clear()