class Solution {
    public List<String> fullJustify(String[] words, int maxWidth) {

        List<String> result = new ArrayList<>();
        int i = 0;

        while(i < words.length) {

            int j = i;
            int length = 0;

            while(j < words.length && length + words[j].length() + (j - i) <= maxWidth) {
                length += words[j].length();
                j++;
            }

            int spaces = maxWidth - length;
            int gap = j - i - 1;

            String line = "";

            if(j == words.length || gap == 0) {

                for(int k = i; k < j; k++) {
                    line += words[k];

                    if(k < j - 1) {
                        line += " ";
                    }
                }

                while(line.length() < maxWidth) {
                    line += " ";
                }

            } else {

                int eachSpace = spaces / gap;
                int extraSpace = spaces % gap;

                for(int k = i; k < j; k++) {

                    line += words[k];

                    if(k < j - 1) {

                        for(int x = 0; x < eachSpace; x++) {
                            line += " ";
                        }

                        if(extraSpace > 0) {
                            line += " ";
                            extraSpace--;
                        }
                    }
                }
            }

            result.add(line);
            i = j;
        }

        return result;
    }
}