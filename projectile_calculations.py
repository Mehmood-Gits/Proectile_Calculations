def projectiles():
    import math

    G = 9.80665

    def deg_to_rad(deg):
        return math.radians(deg)

    def theta():
        user_input = input("Enter Angle(0) in degrees [Leave blank to Calculate]: ").strip()
        if user_input == "":
            v_y = float(input("Enter Vertical velocity component (v-y): "))
            v_x = float(input("Enter Horizontal velocity component (v-x): "))
            angle_rad = math.atan2(v_y, v_x) 
            theta_val = math.degrees(angle_rad)
        else:
            theta_val = float(user_input)
            
        return theta_val

    def x_distance():
        h_v = float(input("Enter Horizontal Velocity(v-x): "))
        t_x = float(input("Enter Time(t) for Horizontal Distance: "))
        x_distance = h_v * t_x
        return x_distance

    def y_distance():
        t_y = float(input("Enter Time(t) for Vertical Distance: "))
        y_distance = float((1/2) * (G) * ((t_y)**(2)))
        return y_distance

    def x_component_velocity():
        v_i = float(input("Enter initial-velocity(v-i): "))
        angle = theta()
        v_fx = v_i * (math.cos(deg_to_rad(angle)))
        return v_fx

    def y_component_velocity():
        v_i = float(input("Enter initial-velocity(v-i): "))
        angle = theta()
        t = float(input("Enter Time(t): "))
        v_fy = v_i * math.sin(deg_to_rad(angle)) - (G) * (t)
        return v_fy

    def v_magitude():
        v_fx_input = input("Enter Horizontal-Component(v-fx) [Leave blank to calculate]: ").strip()
        if v_fx_input == "":
            v_fx = x_component_velocity()
        else:
            v_fx = float(v_fx_input)
            
        v_fy_input = input("Enter Vertical-Component(v-fy) [Leave blank to calculate]: ").strip()
        if v_fy_input == "":
            v_fy = y_component_velocity()
        else:
            v_fy = float(v_fy_input)

        v = float((((v_fy)**(2)) + ((v_fx)**2))**(1/2))
        return v

    def proj_height():
        v_i = float(input("Enter Initial-Velocity(v-i): "))
        angle = theta()
        proj_h = float(((v_i**2) * (math.sin(deg_to_rad(angle))**2)) / (2 * G))
        return proj_h

    def proj_time_flight():
        v_i = float(input("Enter Initial-Velocity(v-i): "))
        angle = theta()
        t_flight = float((2 * v_i * math.sin(deg_to_rad(angle)) / G ))
        return t_flight

    def proj_range():
        v_i = float(input("Enter Initial-Velocity(v-i): "))
        angle = theta()
        proj_range = float(math.sin(2 * deg_to_rad(angle)) * (v_i**2) / G )
        return proj_range

    print("██████╗ ██████╗  ██████╗      ██╗███████╗ ██████╗████████╗██╗██╗     ███████╗███████╗")
    print("██╔══██╗██╔══██╗██╔═══██╗     ██║██╔════╝██╔════╝╚══██╔══╝██║██║     ██╔════╝██╔════╝")
    print("██████╔╝██████╔╝██║   ██║     ██║█████╗  ██║        ██║   ██║██║     █████╗  ███████╗")
    print("██╔═══╝ ██╔══██╗██║   ██║██   ██║██╔══╝  ██║        ██║   ██║██║     ██╔══╝  ╚════██║")
    print("██║     ██║  ██║╚██████╔╝╚█████╔╝███████╗╚██████╗   ██║   ██║███████╗███████╗███████║")
    print("╚═╝     ╚═╝  ╚═╝ ╚═════╝  ╚════╝ ╚══════╝ ╚═════╝   ╚═╝   ╚═╝╚══════╝╚══════╝╚══════╝")

    print("║                                        ║                                       ║")
    print("╚══════ 1) Projectile Height             ╚══════ 4) X-Component Velocity         ╚══════ 7) Horizontal-Distance (X)")           
    print("║                                        ║                                       ║")
    print("║                                        ║                                       ║")
    print("╚══════ 2) Projectile Time of Flight     ╚══════ 5) Y-Component Velocity         ╚══════ 8) Vertical-Distance (Y)")
    print("║                                        ║                                       ║")
    print("║                                        ║                                       ║")
    print("╚══════ 3) Projectile Range              ╚══════ 6) Magnitude of Velocity        ╚══════ 9) Angle (0)")
    print("║")
    print("╚════ What do you want to Measure?")
    print("║")

    choice = input("╚══════ ")

    try:
        choice = int(choice)
        if choice == 1:
            ans = proj_height()
            print(f"The Projectile-Height is {ans}")

        elif choice == 2:
            ans = proj_time_flight()
            print(f"The Projectile Time of Flight is {ans}")
            
        elif choice == 3:
            ans = proj_range()
            print(f"The Projectile-Range is {ans}")

        elif choice == 4:
            ans = x_component_velocity()
            print(f"The X-component velocity (v-fx) is {ans}")

        elif choice == 5:
            ans = y_component_velocity()
            print(f"The Y-component velocity (v-fy) is {ans}")

        elif choice == 6:
            ans = v_magitude()
            print(f"The Magnitude of Velocity is {ans}")

        elif choice == 7:
            ans = x_distance()
            print(f"The Horizontal-distance (X) is {ans}")

        elif choice == 8:
            ans = y_distance()
            print(f"The Vertical-distance (Y) is {ans}")

        elif choice == 9:
            ans = theta()
            print(f"Your Angle (0) is {ans}")

        else:
            print("The Option you Selected Doesn't exist")
        
    except:
        print("The Option you Selected Doesn't exist")

if __name__ == "__main__":
    while True:
        projectiles()