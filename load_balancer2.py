#!/usr/bin/env python3
"""Load balancing: round-robin, weighted, least-connections, consistent hash."""
import sys, hashlib

class RoundRobin:
    def __init__(self, servers): self.servers = servers; self.idx = 0
    def next(self):
        server = self.servers[self.idx % len(self.servers)]
        self.idx += 1; return server

class WeightedRoundRobin:
    def __init__(self, servers):
        self.servers = []; 
        for name, weight in servers:
            self.servers.extend([name]*weight)
        self.idx = 0
    def next(self):
        server = self.servers[self.idx % len(self.servers)]
        self.idx += 1; return server

class LeastConnections:
    def __init__(self, servers):
        self.connections = {s: 0 for s in servers}
    def next(self): return min(self.connections, key=self.connections.get)
    def connect(self, server): self.connections[server] += 1
    def disconnect(self, server): self.connections[server] = max(0, self.connections[server]-1)

class IPHash:
    def __init__(self, servers): self.servers = servers
    def next(self, client_ip):
        h = int(hashlib.md5(client_ip.encode()).hexdigest(), 16)
        return self.servers[h % len(self.servers)]

def main():
    servers = ["s1","s2","s3"]
    rr = RoundRobin(servers)
    print(f"Round Robin: {[rr.next() for _ in range(9)]}")
    wrr = WeightedRoundRobin([("s1",3),("s2",2),("s3",1)])
    print(f"Weighted RR: {[wrr.next() for _ in range(12)]}")
    lc = LeastConnections(servers)
    lc.connect("s1"); lc.connect("s1"); lc.connect("s2")
    print(f"Least Conn: {lc.next()} (s1={lc.connections['s1']}, s2={lc.connections['s2']})")
    ih = IPHash(servers)
    print(f"IP Hash: {ih.next('192.168.1.1')}, {ih.next('10.0.0.1')}")

if __name__ == "__main__": main()
