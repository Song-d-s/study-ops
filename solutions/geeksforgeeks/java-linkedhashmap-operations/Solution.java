class Solution {
    public void put(LinkedHashMap<Integer,Integer> m,int k,int v) { m.put(k,v); }
    public int get(LinkedHashMap<Integer,Integer> m,int k) { return m.getOrDefault(k,-1); }
    public int remove(LinkedHashMap<Integer,Integer> m,int k) {
        Integer v=m.remove(k);
        return v==null ? -1 : v;
    }
    public boolean containsKey(LinkedHashMap<Integer,Integer> m,int k) { return m.containsKey(k); }
    public int size(LinkedHashMap<Integer,Integer> m) { return m.size(); }
    public boolean isEmpty(LinkedHashMap<Integer,Integer> m) { return m.isEmpty(); }
}
