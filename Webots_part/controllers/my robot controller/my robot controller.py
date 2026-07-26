import salabim as sim
import random

# CRITICAL FIX: Tell Salabim to accept standard Python 'yield' generator syntax
sim.yieldless(False)

# --- GLOBAL SIMULATION PARAMETERS ---
SIM_TIME = 24 * 30             # 1 operating month (720 hours)
HANDLING_COST_PER_METER = 0.5  # 0.5 EGP per meter
HANDLING_SPEED_MPS = 1.0 / 3.0 # 3 seconds per meter = 0.333 m/s
MTBF = 120.0                   # Mean Time Between Failures (hours)
MTTR = 8.0                     # Mean Time To Repair (hours)

# Machine index mappings 
MACHINE_LABELS = ['Machine A (Boring)', 'Machine B (Grinding)', 'Machine C (Hydraulic Press)', 'Machine D (Shaft Skiving)', 'Machine E (Lathe)']
ROUTING_SEQUENCE = [0, 1, 2, 3, 4] # Sequence: A -> B -> C -> D -> E

# 1. Current Layout Cross-Distance Matrix (Baseline)
current_distances = [
    [0.0,  15.0, 11.5, 8.0,  20.0],
    [15.0, 0.0,  7.0,  12.0, 10.0],
    [11.5, 7.0,  0.0,  5.0,  14.0],
    [8.0,  12.0, 5.0,  0.0,  18.0],
    [20.0, 10.0, 14.0, 18.0, 0.0]
]

# 2. Proposed Layout Cross-Distance Matrix (Optimized Tighter Cells)
proposed_distances = [
    [0.0, 5.0, 3.5, 4.0, 8.0],
    [5.0, 0.0, 3.0, 6.0, 4.0],
    [3.5, 3.0, 0.0, 2.0, 7.0],
    [4.0, 6.0, 2.0, 0.0, 9.0],
    [8.0, 4.0, 7.0, 9.0, 0.0]
]


# --- MODEL COMPONENTS ---

class Machine(sim.Resource):
    def __init__(self, name, env, *args, **kwargs):
        super().__init__(name=name, env=env, *args, **kwargs)
        # Attach a dedicated background breakdown cycle to this machine
        BreakdownManager(machine=self, env=env)


class BreakdownManager(sim.Component):
    def __init__(self, machine, *args, **kwargs):
        self.machine = machine
        super().__init__(*args, **kwargs)

    def process(self):
        while True:
            # 1. Machine runs smoothly until MTBF expires (Exponential distribution)
            yield self.hold(random.expovariate(1.0 / MTBF))
            
            # 2. Machine breaks down: Request/occupy its capacity to block product lines
            yield self.request(self.machine)
            
            # 3. Down time duration for repair (Normal distribution around MTTR)
            yield self.hold(max(1.0, random.normalvariate(MTTR, 1.5)))
            
            # 4. Repair finished: Release capacity back to workers
            self.release(self.machine)


class PartGenerator(sim.Component):
    def process(self):
        part_id = 1
        while True:
            # Generate roughly 120 orders per month (average 1 arrival every 6 hours)
            yield self.hold(random.expovariate(1.0 / 6.0))
            Part(name=f"Part_{part_id}", env=self.env)
            part_id += 1


class Part(sim.Component):
    def process(self):
        env = self.env
        previous_idx = None
        
        for current_idx in ROUTING_SEQUENCE:
            target_machine = env.workshop_machines[current_idx]
            
            # Calculate manual material handling transit metrics
            if previous_idx is not None:
                distance = env.active_matrix[previous_idx][current_idx]
                env.metrics_total_distance += distance
                env.metrics_total_cost += (distance * HANDLING_COST_PER_METER)
                
                # Manual transit duration (Convert seconds to simulation hours)
                transit_hours = (distance / HANDLING_SPEED_MPS) / 3600.0
                yield self.hold(transit_hours)
            
            # Request machine, queue if it's processing or broken down
            yield self.request(target_machine)
            
            # Standard active machining process duration (e.g., 45 mins = 0.75 hours)
            yield self.hold(0.75)
            
            self.release(target_machine)
            previous_idx = current_idx
            
        # Increment the completed parts tracker when routing finishes
        env.parts_processed_count += 1


# --- SIMULATION ENGINE WRAPPER ---

def run_workshop_simulation(distance_matrix, layout_title):
    # Establish a completely fresh simulation instance
    env = sim.Environment(trace=False, time_unit='hours', animate=False)
    
    # Bind tracking metrics directly to this environment scope
    env.active_matrix = distance_matrix
    env.metrics_total_distance = 0.0
    env.metrics_total_cost = 0.0
    env.parts_processed_count = 0  
    
    # Initialize the 5 production machines
    env.workshop_machines = [Machine(name=label, env=env, capacity=1) for label in MACHINE_LABELS]
    
    # Trigger production generator loop
    PartGenerator(env=env)
    
    # Execute full month timeline
    env.run(duration=SIM_TIME)
    
    # Compile performance results
    results = {
        "title": layout_title,
        "parts_processed": env.parts_processed_count,  
        "distance": env.metrics_total_distance,
        "cost": env.metrics_total_cost,
        "utilization": [m.occupancy.mean() * 100 for m in env.workshop_machines]
    }
    return results


# --- EXECUTE LAYOUT COMPARISON EVALUATION ---
if __name__ == "__main__":
    print("Initializing Lathe Workshop Simulation Engine...")
    random.seed(42) # Fixed seed ensures fairness in comparing both layouts
    
    # Run Baseline
    current_results = run_workshop_simulation(current_distances, "CURRENT WORKSHOP LAYOUT")
    
    # Run Optimization
    proposed_results = run_workshop_simulation(proposed_distances, "PROPOSED OPTIMIZED LAYOUT")
    
    # Formatting clean string strings for alignment
    cur_cost_str = f"{current_results['cost']:.2f} EGP"
    prop_cost_str = f"{proposed_results['cost']:.2f} EGP"
    
    # --- PRINT COMPREHENSIVE COMPARISON REPORT ---
    print("\n" + "="*69)
    print("             FACILITY LAYOUT OPTIMIZATION ANALYSIS")
    print("="*69)
    print(f"{'Performance Metric':<32} | {'Current Layout':<16} | {'Proposed Layout':<16}")
    print("-"*69)
    print(f"{'Total Handled Volume (Parts)':<32} | {current_results['parts_processed']:<16} | {proposed_results['parts_processed']:<16}")
    print(f"{'Total Material Travel (m)':<32} | {current_results['distance']:<16.2f} | {proposed_results['distance']:<16.2f}")
    print(f"{'Total Material Handling Cost':<32} | {cur_cost_str:<16} | {prop_cost_str:<16}")
    
    # Cost savings delta calculation
    savings_percent = ((current_results['cost'] - proposed_results['cost']) / current_results['cost']) * 100
    print(f"{'Net Financial Savings (%)':<32} | {'-':<16} | {savings_percent:.2f}% Savings")
    
    print("-"*69)
    print("                 MACHINE UTILIZATION BREAKDOWN")
    print("-"*69)
    for i, label in enumerate(MACHINE_LABELS):
        cur_util = f"{current_results['utilization'][i]:.1f}% Use"
        prop_util = f"{proposed_results['utilization'][i]:.1f}% Use"
        print(f"{label:<32} | {cur_util:<16} | {prop_util:<16}")
    print("="*69)