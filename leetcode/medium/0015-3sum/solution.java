class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        HashSet<String> seen = new HashSet<>();

        for(int i = 0; i < nums.length; i++) {
            HashSet<Integer> set = new HashSet<>();

            for(int j = i + 1; j < nums.length; j++) {
                int needed = -(nums[i] + nums[j]);

                if(set.contains(needed)) {
                    int a = nums[i];
                    int b = nums[j];
                    int c = needed;

                    int[] arr = {a, b, c};
                    Arrays.sort(arr);

                    String key = arr[0] + "," + arr[1] + "," + arr[2];

                    if(!seen.contains(key)) {
                        result.add(Arrays.asList(arr[0], arr[1], arr[2]));
                        seen.add(key);
                    }
                }

                set.add(nums[j]);
            }
        }

        return result;
    }
}