impl Solution {
    pub fn car_fleet(
        target: i32,
        position: Vec<i32>,
        speed: Vec<i32>,
    ) -> i32 {
        let mut stack = Vec::<usize>::new();
        let mut sorted_speeds = vec![0; target as usize];

        for (&pos, &spd) in position.iter().zip(speed.iter()) {
            sorted_speeds[pos as usize] = spd;
        }

        for car_index in 0..sorted_speeds.len() {
            let car_speed = sorted_speeds[car_index];

            if car_speed == 0 {
                continue;
            }

            while let Some(&top_index) = stack.last() {
                let top_speed = sorted_speeds[top_index];
                let speed_diff = top_speed - car_speed;

                if speed_diff <= 0 {
                    break;
                }

                let distance_diff = (car_index - top_index) as i64;
                let remaining_distance = (target - car_index as i32) as i64;

                if distance_diff * car_speed as i64
                    <= remaining_distance * speed_diff as i64
                {
                    stack.pop();
                } else {
                    break;
                }
            }

            stack.push(car_index);
        }

        stack.len() as i32
    }
}