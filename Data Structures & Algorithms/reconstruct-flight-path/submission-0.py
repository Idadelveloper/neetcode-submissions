class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(deque)
        for src, dst in tickets:
            graph[src].append(dst)
        for s in graph:
            graph[s] = deque(sorted(graph[s]))

        res = []

        def dfs(s):
            while graph[s]:
                dfs(graph[s].popleft())   # smallest destination first
            res.append(s)                 # post-order append

        dfs("JFK")
        return res[::-1]

        