#include <vector>      
#include <cmath>      
#include <iostream>


std::vector<double> log_returns(const std::vector<double>& xs) {
    std::vector<double> out;
    out.reserve(xs.size());
    for (std::size_t i = 1; i < xs.size(); i++) {
        out.push_back(std::log(xs[i]) - std::log(xs[i-1]));
    }
    return out;
}

int main() {
    std::vector<double> xs = {100.0, 101.0, 99.0, 102.0};
    for (double v : log_returns(xs)) {
        std::cout << v << "\n";
    }
    return 0;
}