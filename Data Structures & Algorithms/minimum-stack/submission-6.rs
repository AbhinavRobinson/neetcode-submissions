struct MinStack {
    stack: Vec<i32>,
    min_stack: Vec<i32>
}

impl MinStack {
    pub fn new() -> Self {
        return MinStack{stack: Vec::new(), min_stack: Vec::new()};
    }

    pub fn push(&mut self, val: i32) {
        self.stack.push(val);
        match self.min_stack.last() {
            Some(&min) if val <= min => self.min_stack.push(val),
            None => self.min_stack.push(val),
            _ => {}
        }
    }

    pub fn pop(&mut self) {
        if let Some(number) = self.stack.pop() {
            if self.min_stack.last() == Some(&number) {
                self.min_stack.pop();
            }
        }
    }

    pub fn top(&self) -> i32 {
        *self.stack.last().expect("empty")
    }

    pub fn get_min(&self) -> i32 {
        *self.min_stack.last().expect("empty")
    }
}
