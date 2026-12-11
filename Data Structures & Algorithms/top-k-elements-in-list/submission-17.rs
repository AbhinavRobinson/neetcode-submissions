use std::collections::HashMap;

impl Solution {
    pub fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32> {
        let n = nums.len();
        let mut freq = HashMap::new();
        for num in nums {
            *freq.entry(num).or_insert(0) += 1;
        }
        let mut buckets = vec![Vec::new(); n+1];
        for (num, count) in freq {
            buckets[count].push(num);
        }
        let mut topK = Vec::new();
        for bucket in buckets.into_iter().rev() {
            for num in bucket {
                topK.push(num);
                if topK.len() == k as usize {
                    return topK;
                }
            }
        }
        return topK;
    }
}
