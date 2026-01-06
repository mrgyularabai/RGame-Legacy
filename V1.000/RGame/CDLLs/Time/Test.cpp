#include "pch.h"
#include "Pause.h"
#include <vector>

extern "C" __declspec(dllexport) void test();

void test()
{
	std::vector<int> vec = { 1,2,3,4,5 };
	vec.erase(std::remove(vec.begin(), vec.end(), 3), vec.end());

	for (auto el : vec) 
	{
		std::cout << el << "\n";
	}
}