use std::fs;

fn main() -> std::io::Result<()> {
    let input = fs::read_to_string("input.txt")?;

    let map: Vec<Vec<char>> = input.lines()
                                   .map(str::trim)
                                   .filter(|line| !line.is_empty())
                                   .map(|line| line.chars().collect())
                                   .collect();
    let rows = map.len();
    let cols = map[0].len();

    let mut squares = 0;
    for n in 0..rows  {
        for m in 0..cols {
            if map[n][m] == '#' {
                let mut len_square = 0;
                for next_corner in m+1..cols {
                    len_square += 1;
                    if map[n][next_corner] == '#' {
                        if (len_square + n) < rows {
                            if map[n+len_square][m] == '#' && map[n+len_square][next_corner] == '#' {
                                squares += 1;
                            }
                        }
                    }
                }
            }
        }
    }
    println!("{}", squares);
    Ok(())
}
