import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {

        List<List<String>> answer = new ArrayList<>();
        boolean[] used = new boolean[strs.length];

        for(int i = 0; i < strs.length; i++) {

            if(used[i]) {
                continue;
            }

            List<String> group = new ArrayList<>();
            group.add(strs[i]);
            used[i] = true;

            char[] first = strs[i].toCharArray();
            Arrays.sort(first);

            for(int j = i + 1; j < strs.length; j++) {

                if(used[j]) {
                    continue;
                }

                char[] second = strs[j].toCharArray();
                Arrays.sort(second);

                if(Arrays.equals(first, second)) {
                    group.add(strs[j]);
                    used[j] = true;
                }
            }

            answer.add(group);
        }

        return answer;
    }
}