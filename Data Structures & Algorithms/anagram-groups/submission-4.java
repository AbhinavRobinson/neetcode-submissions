class Solution {
    public boolean isAnagram(String a, String b) {
        if (a.length() != b.length()) {
            return false;
        }

        HashMap<Character, Integer> amap = new HashMap<>();
        HashMap<Character, Integer> bmap = new HashMap<>();

        for (int i = 0; i < a.length(); i++) {
            int ai = amap.getOrDefault(a.charAt(i), 0);
            amap.put(a.charAt(i), ai+1);
            int bi = bmap.getOrDefault(b.charAt(i), 0);
            bmap.put(b.charAt(i), bi+1);
        }

        for (Character key: amap.keySet()) {
            int ai = amap.get(key);
            int bi = bmap.getOrDefault(key, 0);
            if (ai != bi) {
                return false;
            } 
        }

        return true;
    }

    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> grams = new HashMap<>();

        for (int i = 0; i < strs.length; i++) {
            boolean found = false;
            for (String key: grams.keySet()) {
                if (isAnagram(strs[i], key)) {
                    List<String> list = grams.get(key);
                    list.add(strs[i]);
                    grams.put(key, list);
                    found = true;
                    break;
                }
            }
            if (found == false) {
                List<String> newList = new ArrayList<>();
                newList.add(strs[i]);
                grams.put(strs[i], newList);
            }
        }

        List<List<String>> result = new ArrayList<>();

        for (String key: grams.keySet()) {
            result.add(grams.get(key));
        }

        return result; 
    }
}
