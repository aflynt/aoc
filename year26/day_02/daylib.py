

class WaypointManager:
    def __init__(self, start_wp=None):
        if start_wp is not None:
            if start_wp == "r":
                self.waypoints = ["r", "o", "y", "g", "b", "v"]
            elif start_wp == "o":
                self.waypoints = ["o", "y", "g", "b", "v", "r"]
            elif start_wp == "y":
                self.waypoints = ["y", "g", "b", "v", "r", "o"]
            elif start_wp == "g":
                self.waypoints = ["g", "b", "v", "r", "o", "y"]
            elif start_wp == "b":
                self.waypoints = ["b", "v", "r", "o", "y", "g"]
            elif start_wp == "v":
                self.waypoints = ["v", "r", "o", "y", "g", "b"]
            else:
                self.waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
        else:
            self.waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
        self.i = 0

    def reset(self):
        self.i = 0

    def get_current_position(self):
        return self.waypoints[self.i]

    def step_forward(self):
        self.i = (self.i + 1) % len(self.waypoints)
        return self.waypoints[self.i]

    def step_n(self, n):
        self.i = (self.i + n) % len(self.waypoints)
        return self.waypoints[self.i]

    def get_next_waypoint(self, waypoint_target=None, ignore_current=False):
        dx = 0
        waypoint = self.get_current_position()
        if ignore_current:
            waypoint = self.step_forward()
            dx += 1
        if waypoint_target is not None:
            while waypoint != waypoint_target:
                waypoint = self.step_forward()
                dx += 1
        return waypoint, dx

    def report_distance_to_waypoint(self, waypoint_target):

        # create map from waypoint_target to distance to any other waypoint type
        distance_map = {}
        for i, wp in enumerate(self.waypoints):
            distance_map[wp] = (i - self.waypoints.index(waypoint_target)) % len(self.waypoints)
        return distance_map[waypoint_target]


class Program:
    def __init__(self, wp_ts, start_wp=None):
        self.wp_ts = wp_ts # waypoint targets string
        self.waypoint_manager = WaypointManager(start_wp=start_wp)

    def run(self):
        dx_total = 0
        for wp_t in self.wp_ts:
            check_location = self.waypoint_manager.get_current_position()
            #print (f"target {wp_t} while at Waypoint {check_location}")
            # do they match?
            if wp_t == check_location:
                #print(f"Match! {wp_t} == {check_location}")
                #print(f"Moving to next matching waypoint...")
                waypoint, dx = self.waypoint_manager.get_next_waypoint(waypoint_target=wp_t, ignore_current=True)
                #print(f"Moved {dx} steps to Waypoint {waypoint}")
                dx_total += dx
            else:
                #print(f"No match. {wp_t} != {check_location}")
                #print(f"Moving to next waypoint...")
                waypoint, dx = self.waypoint_manager.get_next_waypoint(waypoint_target=wp_t)
                #print(f"Moved {dx} steps to Waypoint {waypoint}")
                dx_total += dx
        return dx_total


def generate_map():
    # Part 2: Run the program with the given string

    dst_map = {}

    chars = ["r", "o", "y", "g", "b", "v"]

    for src in chars:
        dst_map[src] = []
        for dst in chars:
            prog = Program(dst, start_wp=src)
            dx = prog.run()
            #print(f"src {src} -> {dst}: {dx}")
            dst_map[src].append((dx, dst))


    return dst_map

def p1(final_str: str = ""):
    prog = Program(final_str)
    dx = prog.run()
    return dx

def p2(final_str: str = ""):

    str_list = list(final_str)

    dst_map = generate_map()

    # pop the first character from the list and use it as the starting waypoint
    starting_waypoint = 'r'
    current_waypoint = starting_waypoint
    wm = WaypointManager(start_wp=current_waypoint)
    dx_all = 0

    while str_list:
        # get set of possible waypoints from the remaining characters in the list
        possible_waypoints = set(str_list)
        # find the distance to each possible waypoint from the starting waypoint
        max_distance = 0
        max_waypoint = current_waypoint

        # get list of distances, wp for src_pt
        for dist,wp in dst_map[current_waypoint]:
            if wp in possible_waypoints:
                if dist > max_distance:
                    max_distance = dist
                    max_waypoint = wp

        # step the waypoint manager to the next waypoint and get the new current waypoint
        current_waypoint = wm.step_n(max_distance)
        dx_all += max_distance

        # pop the max waypoint from the list and use it as the next starting waypoint
        str_list.remove(max_waypoint)
    return dx_all
