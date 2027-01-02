class Solution {
    public int maximalRectangle(char[][] matrix) {
        if (matrix.length == 0) return 0;

        int m = matrix.length, n = matrix[0].length;
        int[] heights = new int[n];
        int maxArea = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                heights[j] = matrix[i][j] == '1'
                    ? heights[j] + 1 : 0;
            }

            Stack<Integer> st = new Stack<>();

            for (int j = 0; j <= n; j++) {
                int h = j == n ? 0 : heights[j];

                while (!st.isEmpty() &&
                       heights[st.peek()] > h) {
                    int height = heights[st.pop()];
                    int width = st.isEmpty()
                        ? j : j - st.peek() - 1;

                    maxArea = Math.max(maxArea, height * width);
                }

                st.push(j);
            }
        }

        return maxArea;
    }
}
