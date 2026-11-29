class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        map = defaultdict(int)
        count_array = [[] for i in range(len(nums) + 1)]

        for num in nums:
            map[num] += 1
        
        for nums, freq in map.items():
            count_array[freq].append(nums)

        result = []
        
        for i in range(len(count_array) -1, 0, -1):
            for num in count_array[i]:
                result.append(num)
                if (len(result)) == k:
                    return result




        


        

        

        

        