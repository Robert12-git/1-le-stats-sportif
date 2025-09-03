"""ThreadPool and Task implementation"""

from queue import Queue
from threading import Thread, Lock
import os

lock = Lock()

class ThreadPool:
    """ThreadPool to have possible jobs"""
    def __init__(self):
        # You must implement a ThreadPool of TaskRunners
        # Your ThreadPool should check if an environment variable TP_NUM_OF_THREADS is defined
        # If the env var is defined, that is the number of threads to be used by the thread pool
        # Otherwise, you are to use what the hardware concurrency allows
        # You are free to write your implementation as you see fit, but
        # You must NOT:
        #   * create more threads than the hardware concurrency allows
        #   * recreate threads for each task
        num_threads = int(os.getenv('TP_NUM_OF_THREADS', os.cpu_count()))
        self.jobs_status = []
        self.task_queue = Queue()
        self.threads = []
        self.jobs = 0
        for _ in range(num_threads):
            self.threads.append(TaskRunner(self.task_queue, self.jobs_status, self.jobs))

    def submit(self, task, job_id, args = None):
        """add job to pool"""
        self.task_queue.put((task, job_id, args, False))

    def close(self):
        """end all processes and remove ThreadPool"""
        for _ in range(len(self.threads)):
            self.task_queue.put((None, None, None, True))  # Add sentinel to stop threads
        for thread in self.threads:
            thread.join()

class TaskRunner(Thread):
    """Class of a job"""
    def __init__(self, task_queue, jobs_status, jobs):
        super().__init__()
        self.task_queue = task_queue
        self.jobs_status = jobs_status
        self.jobs = jobs
        self.daemon = True
        self.start()

    def run(self):
        while True:
            # Get pending job
            # Execute the job and save the result to disk
            # Repeat until graceful_shutdown
            if self.task_queue.qsize() > 0:
                task, job_id, args, close_thread = self.task_queue.get()
                if close_thread is True:
                    break

                self.jobs_status.append({f'job_id_{job_id}': 'running'})
                with lock:
                    self.jobs = self.jobs + 1

                if args is None and task is not None and job_id is not None:
                    res = task(job_id)
                elif task is not None and args is not None and job_id is not None:
                    res = task(job_id, args)

                self.task_queue.task_done()
                self.jobs_status[len(self.jobs_status) -
                                 1] = {f'job_id_{job_id}': 'done', 'data': res}
                with lock:
                    self.jobs = self.jobs - 1
