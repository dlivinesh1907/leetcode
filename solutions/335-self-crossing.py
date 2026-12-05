class Solution:
    def isSelfCrossing(self, distance: list[int]) -> bool:
        n = len(distance)
        if n < 4:
            return False
        
        i = 0
        while i < n and (i + 3 >= n or distance[i] < distance[i + 2] or (i + 4 < n and distance[i] + distance[i + 4] < distance[i + 2])):
            if i + 3 < n and distance[i + 1] <= distance[i + 3] and distance[i] >= distance[i + 2]:
                return True
            i += 1
            
        if i >= n or i + 3 >= n:
            return False
            
        if distance[i + 1] == distance[i + 3] and (i + 4 >= n or distance[i] + distance[i + 4] >= distance[i + 2]):
            return True
        if i + 4 < n and distance[i + 1] <= distance[i + 3] and distance[i] + distance[i + 4] >= distance[i + 2]:
            return True
                
        return False