pub fn double(x: i64) -> i64 {
    x * 2
}

#[cfg(test)]
mod tests {
    use super::double;

    #[test]
    #[ignore]
    fn doubles_two() {
        assert_eq!(double(2), 4);
    }
}
