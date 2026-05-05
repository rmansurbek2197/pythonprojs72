class Process:
    def __init__(self, name, arrival_time, burst_time):
        self.name = name
        self.arrival_time = arrival_time
        self.burst_time = burst_time

class Scheduler:
    def __init__(self):
        self.processes = []
        self.current_time = 0

    def add_process(self, process):
        self.processes.append(process)
        self.processes.sort(key=lambda x: x.arrival_time)

    def schedule(self):
        while self.processes:
            for process in self.processes:
                if process.arrival_time <= self.current_time:
                    print(f"Executing process {process.name} at time {self.current_time}")
                    self.current_time += process.burst_time
                    self.processes.remove(process)
                    break
            else:
                self.current_time += 1

class RoundRobinScheduler:
    def __init__(self, quantum):
        self.processes = []
        self.current_time = 0
        self.quantum = quantum

    def add_process(self, process):
        self.processes.append(process)
        self.processes.sort(key=lambda x: x.arrival_time)

    def schedule(self):
        while self.processes:
            for process in self.processes:
                if process.arrival_time <= self.current_time:
                    print(f"Executing process {process.name} at time {self.current_time}")
                    executed_time = min(self.quantum, process.burst_time)
                    self.current_time += executed_time
                    process.burst_time -= executed_time
                    if process.burst_time <= 0:
                        self.processes.remove(process)
                    break
            else:
                self.current_time += 1

class PriorityScheduler:
    def __init__(self):
        self.processes = []
        self.current_time = 0

    def add_process(self, process, priority):
        self.processes.append((process, priority))
        self.processes.sort(key=lambda x: (x[0].arrival_time, x[1]))

    def schedule(self):
        while self.processes:
            for process, priority in self.processes:
                if process.arrival_time <= self.current_time:
                    print(f"Executing process {process.name} at time {self.current_time}")
                    self.current_time += process.burst_time
                    self.processes.remove((process, priority))
                    break
            else:
                self.current_time += 1

def main():
    scheduler = Scheduler()
    scheduler.add_process(Process("P1", 0, 5))
    scheduler.add_process(Process("P2", 2, 3))
    scheduler.add_process(Process("P3", 4, 1))
    scheduler.schedule()

    round_robin_scheduler = RoundRobinScheduler(2)
    round_robin_scheduler.add_process(Process("P1", 0, 5))
    round_robin_scheduler.add_process(Process("P2", 2, 3))
    round_robin_scheduler.add_process(Process("P3", 4, 1))
    round_robin_scheduler.schedule()

    priority_scheduler = PriorityScheduler()
    priority_scheduler.add_process(Process("P1", 0, 5), 1)
    priority_scheduler.add_process(Process("P2", 2, 3), 2)
    priority_scheduler.add_process(Process("P3", 4, 1), 3)
    priority_scheduler.schedule()

if __name__ == "__main__":
    main()