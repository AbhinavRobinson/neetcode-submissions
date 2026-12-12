impl Solution {
    pub fn daily_temperatures(temperatures: Vec<i32>) -> Vec<i32> {
        let mut stack = Vec::<usize>::new();
        let mut forcast = vec![0; temperatures.len()];
        for i in 0..temperatures.len() {
            while let Some(&t) = stack.last() {
                if temperatures[i] <= temperatures[t] {
                    break;
                }
                stack.pop();
                forcast[t] = (i - t) as i32;
            }
            stack.push(i);
        }
        forcast
    }
}
