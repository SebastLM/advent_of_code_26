use std::collections::HashSet;




#[derive(Clone, Copy, Debug)]
enum Op {
    Change(i64, i64),
    Add(i64),
    Divide,
    Bksp,
    Multiply(i64),
    Oct,
}

fn apply(op: Op, num: i64) -> i64 {
    match op {
        Op::Change(n, m) => change(num, n, m),
        Op::Add(n) => add(num, n),
        Op::Divide => divide(num),
        Op::Bksp => bksp(num),
        Op::Multiply(n) => multiply(num, n),
        Op::Oct => oct(num),
    }
}

fn main() {

    let ops = [
        Op::Oct,
        Op::Change(0, 7),
        Op::Change(1, 9),
        Op::Bksp,
        Op::Multiply(9),
        Op::Divide,
        Op::Add(4),
        Op::Add(9),
        Op::Multiply(8),
    ];


    let mut repeat_val = HashSet::new();
    let mut out: i64 = 0;

    for &a in &ops {
        for &b in &ops {
            for &c in &ops {
                let v = apply(c, apply(b, apply(a, 0)));
                if !repeat_val.contains(&v) {
                    out += v;
                    repeat_val.insert(v);
                }
            }
        }
    }

    println!("{}", out);
}

////////////////////// OP-1
// [n->m]
/*[0->7] [1->9]*/
// if n = 0, m = 
fn change(mut num: i64, n: i64, m: i64) -> i64 {
    let mut changed_num = 0;
    let mut place = 1;
    loop {
        let digit = num % 10;
        changed_num += (if digit == n { m } else { digit }) * place;
        place *= 10;
        num /= 10;
        if num == 0 {
            break;
        }
    }
    changed_num
}



////////////////////// OP-2
fn divide(num: i64) -> i64 {
    num / 2
}


////////////////////// OP-3
fn bksp(num: i64) -> i64 {
    num / 10
}


////////////////////// OP-4
// [*n]
// n: can be either 8 or 9
fn multiply(num: i64, n: i64) -> i64 {
    num * n
}


////////////////////// OP-5
// n: 4 or 9
fn add(num:i64, n: i64) -> i64 {
    num * 10 + n
}


////////////////////// OP-6
fn oct(mut num: i64) -> i64 {
    let mut oct_val = 0;

    let mut prev_num = num;
    let mut digit_pos = 0;
    while num > 0 {
        num = num / 8;
        let remainder = prev_num - num * 8;

        oct_val += remainder * (10_i64.pow(digit_pos));

        prev_num = num;
        digit_pos += 1;
    }
    oct_val
}


