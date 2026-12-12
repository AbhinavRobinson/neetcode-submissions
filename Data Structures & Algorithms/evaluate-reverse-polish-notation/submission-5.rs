impl Solution {
    pub fn eval_rpn(tokens: Vec<String>) -> i32 {
        let mut stack = Vec::<i32>::new();
        for tok in tokens {
            match tok.parse::<i32>() {
                Ok(number) => stack.push(number),
                Err(_) => {
                    let b = stack.pop().expect("empty");
                    let a = stack.pop().expect("empty");
                    let c = match tok.as_str() {
                        "+" => a+b,
                        "-" => a-b,
                        "*" => a*b,
                        "/" => a/b,
                        _ => panic!("unknown token")
                    };
                    stack.push(c);
                }
            }
        }
        stack.pop().expect("empty")
    }
}
