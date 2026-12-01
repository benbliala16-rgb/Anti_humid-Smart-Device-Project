import glob

def get_sensor_thermal(sensor_name):
    for zone in glob.glob('/sys/class/thermal/the>
        try:
            with open(f"{zone}/type", "r") as f:
                if f.read().strip() == sensor_nam>
                    with open(f"{zone}/temp", "r">
                        return float(tf.read().st>
        except Exception:
            continue
    return None

def get_power_watt():
    try:
        with open("/sys/class/power_supply/batter>
            voltage = float(vf.read().strip())
            while voltage > 10:

        with open("/sys/class/power_supply/batter>
            current = abs(float(cf.read().strip()>
            while current > 10:
                current /= 10.0   
        return voltage * current
                                     
    except Exception:
        return 0.0

xo = get_sensor_thermal("xo-therm-adc")
bms = get_sensor_thermal("bms")
t_cpu = get_thermal_sensor("apc0-cpu0-usr")
p_watt = get_power_watt()
if xo is not None and bms is not None:
    avg_temp = (xo + bms) / 2
    print(f"la temperature de la téléphone :{avg_>
    print(f"temperature cp (t_cpu):  {t_cpu:.2f} >
    print(f"watt mesuré (W):   {p_watt:.2f} W")
    print("-" * 35)
    print(f"temperateur exterieur:   {t_ambient:.>
    print("-" * 35
    a = 17.625
    b =  243.04
    alpha = math.log(humidity / 100.0) + ((a * ex>
    dew_point = (b * alpha) / (a - alpha)
