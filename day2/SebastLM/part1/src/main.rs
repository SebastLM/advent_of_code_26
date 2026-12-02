use std::collections::HashMap;

const INPUT: &str = include_str!("../input.txt");

struct Waypoints {
    waypoints: HashMap<char, i32>,
}

impl Waypoints {
    fn new() -> Self {
        let mut waypoints = HashMap::new();
        waypoints.insert('r', 1);
        waypoints.insert('o', 2);
        waypoints.insert('y', 3);
        waypoints.insert('g', 4);
        waypoints.insert('b', 5);
        waypoints.insert('v', 6);
        Self { waypoints }
    }

    fn calculate_jump(&self, prev: char, cur: char) -> i32 {
        let prev_val = self.waypoints[&prev];
        let cur_val = self.waypoints[&cur];
        
        if prev_val == cur_val {
            return 6;
        }

        if prev_val <= cur_val {
            return cur_val - prev_val;
        }
        6 - prev_val + cur_val
    }
}

fn main() {
    let info = Waypoints::new();
    let chars = INPUT.trim().chars();
    let mut prev_waypoint: char = 'r';
    let mut final_val: i32 = 0;

    for cur_waypoint in chars {
        let cur_jump = info.calculate_jump(prev_waypoint, cur_waypoint);
        final_val += cur_jump;
        prev_waypoint = cur_waypoint;
    }

    println!("{}", final_val);
}
