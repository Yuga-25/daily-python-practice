class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        farthest = [-1] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                if right > farthest[left]:
                    farthest[left] = right

        ans = 0
        cur_reach = -1
        i = 0

        while i < n:
            if farthest[i] > cur_reach:
                cur_reach = farthest[i]

            if i <= cur_reach:
                i += 1
                continue

            # Find the start of the next working-bulb coverage (or end of road)
            j = i
            while j < n and farthest[j] < j:
                j += 1

            gap_len = j - i
            ans += (gap_len + 2) // 3

            if j < n:
                if farthest[j] > cur_reach:
                    cur_reach = farthest[j]
            i = j

        return ans
