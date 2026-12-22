class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        time = 0
        ans = 0
        for arr_t, pre_t in customers:
            if time < arr_t:
                time = arr_t
                ans += pre_t
                time = time + pre_t
            else:
                ans += (time + pre_t - arr_t)
                time = time + pre_t
        return ans / len(customers)
