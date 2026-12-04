log_returns <- function(prices) {
    diff(log(prices))
}

print(log_returns(c(100, 101, 99, 102)), digits = 10)