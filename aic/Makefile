# Build helper binaries. -O3 is a guess: the original build flags were not recorded.
all: cut solve_route solve_tune solve_zone solve_base
cut: cut.cpp ; g++ -O3 -o $@ cut.cpp
solve_base: s.cpp ; g++ -O3 -o $@ s.cpp
solve_route: s_route.cpp ; g++ -O3 -o $@ s_route.cpp
solve_tune: s_tune.cpp ; g++ -O3 -o $@ s_tune.cpp
solve_zone: s_zone.cpp ; g++ -O3 -o $@ s_zone.cpp
