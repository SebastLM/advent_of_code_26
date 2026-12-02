use std::collections::HashMap;

const INPUT: &str = include_str!("../input.txt");

fn main() {
    let mut values = HashMap::new();
    let mut lines = INPUT.lines();
    let mut final_values: Vec<&str> = Vec::new();
    let mut lh_value_iter = 0;
    let mut lh_value = 1;

    let first_line = lines.next().unwrap();
    values.insert(first_line, 1);
    final_values.push(first_line);

    let mut lh_appearance = first_line;

    let second_line = lines.next().unwrap();
    values.insert(second_line, 1);
    final_values.push(second_line);

    let third_line = lines.next().unwrap();
    values.insert(third_line, 1);
    final_values.push(third_line);

    for line in lines {
        values.entry(line)
              .and_modify(|count| *count += 1)
              .or_insert(1);

        let val = *values.get(line).unwrap();
        if !final_values.contains(&line) && val > *values.get(lh_appearance).unwrap() {
            final_values[lh_value_iter] = line;
            lh_value = val;
 
            let mut iter = 0;
            for &value in &final_values {
                let possible_lowest_val = *values.get(value).unwrap();
                if possible_lowest_val < lh_value {
                    lh_value_iter = iter;
                    lh_value = possible_lowest_val;
                    lh_appearance = value;
                }
                iter += 1;
            }
        }
    }

    let mut final_val = 1;
    for value in final_values {
        final_val *=  value.trim().parse::<i64>().unwrap();
    }
    println!("{}", final_val);
}

