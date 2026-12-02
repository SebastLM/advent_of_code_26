const INPUT: &str = include_str!("../input.txt");

fn main() {
    let mut count = vec![0; 6];
    count[0] +=1;

    for c in INPUT.trim().chars() {
    match c {
        'r' => count[0] += 1,
        'o' => count[1] += 1,
        'y' => count[2] += 1,
        'g' => count[3] += 1,
        'b' => count[4] += 1,
        'v' => count[5] += 1,
        _ => {}
    }
}
    let mut final_val = 5*5;
    for val in count {
        final_val += (val-1) * 6
    }
    println!("{}", final_val);

}
