#include "pch.h"
#include "CRG_TimePoint.h"



extern "C"
{
    __declspec(dllexport) void Del_CRG_TimePoint(CRG_TimePoint* Tis)
    {
        delete Tis;
    };

    __declspec(dllexport) double CRG_TimePoint_Difference(CRG_TimePoint* Tis, CRG_TimePoint* Right) { return Tis->Difference(Right); };
    __declspec(dllexport) void CRG_TimePoint_Increament(CRG_TimePoint* Tis, double time) { Tis->Increament(time); };
    __declspec(dllexport) void CRG_TimePoint_Increament_s(CRG_TimePoint* Tis, long time) { Tis->Increament_s(time); };
    __declspec(dllexport) void CRG_TimePoint_Increament_ms(CRG_TimePoint* Tis, long time) { Tis->Increament_ms(time); };
    __declspec(dllexport) void CRG_TimePoint_Increament_us(CRG_TimePoint* Tis, long time) { Tis->Increament_us(time); };
    __declspec(dllexport) void CRG_TimePoint_Increament_ns(CRG_TimePoint* Tis, long time) { Tis->Increament_ns(time); };
    __declspec(dllexport) void CRG_TimePoint_Decreament(CRG_TimePoint* Tis, double time) { Tis->Decreament(time); };
    __declspec(dllexport) void CRG_TimePoint_Decreament_s(CRG_TimePoint* Tis, long time) { Tis->Decreament_s(time); };
    __declspec(dllexport) void CRG_TimePoint_Decreament_ms(CRG_TimePoint* Tis, long time) { Tis->Decreament_ms(time); };
    __declspec(dllexport) void CRG_TimePoint_Decreament_us(CRG_TimePoint* Tis, long time) { Tis->Decreament_us(time); };
    __declspec(dllexport) void CRG_TimePoint_Decreament_ns(CRG_TimePoint* Tis, long time) { Tis->Decreament_ns(time); };
    __declspec(dllexport) CRG_TimePoint* CRG_Now() 
    {  
        auto temp = new CRG_TimePoint();
        temp->_timePoint = std::chrono::high_resolution_clock::now();
        return temp;
    };
}

double CRG_TimePoint::Difference( CRG_TimePoint* other)
{
	using namespace std::chrono;
	return duration<double>(_timePoint-(other->_timePoint)).count();
}

void CRG_TimePoint::Increament(double time)
{

    double nanoSec = 0.000000001;

    if (time == 0) return;
    if (time < 0) Decreament(time*-1);
    if (time < nanoSec)return;

    using namespace std::this_thread; // sleep_for, sleep_until
    using namespace std::chrono; // nanoseconds, system_clock, seconds

    if (time - std::floor(time) < nanoSec)
    {
        Increament_s((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Increament_ms((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Increament_us((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Increament_ns((int)std::floor(time));
        return;
    }
}

void CRG_TimePoint::Increament_s(long time)
{
    _timePoint += std::chrono::seconds();
}

void CRG_TimePoint::Increament_ms(long time)
{
    _timePoint += std::chrono::seconds();
}

void CRG_TimePoint::Increament_us(long time)
{
    _timePoint += std::chrono::seconds();
}

void CRG_TimePoint::Increament_ns(long time)
{
    _timePoint += std::chrono::seconds();
}

void CRG_TimePoint::Decreament(double time)
{

    double nanoSec = 0.000000001;

    if (time == 0) return;
    if (time < 0) Increament(time * -1);
    if (time < nanoSec)return;

    using namespace std::this_thread; // sleep_for, sleep_until
    using namespace std::chrono; // nanoseconds, system_clock, seconds

    if (time - std::floor(time) < nanoSec)
    {
        Decreament_s((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Decreament_ms((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Decreament_us((int)std::floor(time));
        return;
    }

    time, nanoSec *= 1000;

    if (time - std::floor(time) < nanoSec)
    {
        Decreament_ns((int)std::floor(time));
        return;
    }
}

void CRG_TimePoint::Decreament_s(long time)
{
    _timePoint -= std::chrono::seconds(time);
}

void CRG_TimePoint::Decreament_ms(long time)
{
    _timePoint -= std::chrono::milliseconds(time);
}

void CRG_TimePoint::Decreament_us(long time)
{
    _timePoint -= std::chrono::microseconds(time);
}

void CRG_TimePoint::Decreament_ns(long time)
{
    _timePoint -= std::chrono::nanoseconds(time);
}