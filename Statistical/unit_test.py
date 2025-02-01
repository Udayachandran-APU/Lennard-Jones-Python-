import matplotlib
from lj_numpy import *
for n in range(18,35):
    particles = spawn_particles(n) # <- change number of particles here
    total_iterations = 100000 # <- change total iterations here
    
    #temperature stuff
    T = 2
    min_temp = 0.005
    Cooling_rate = 0.9995
    
    #empty variables to be utilized in the loop
    min_pot  = np.inf
    iteration = 0
    coords = []
    min_coords = []
    Temps = []
    energies = np.array([])
    accepts = np.array([])
    
    while iteration <= total_iterations:
        pots, pot = dist_pot(particles)
        offset_particles = random_offset(particles, iteration, total_iterations)
        pots_o, pot_o = dist_pot(offset_particles)

        #Send to GLOBAL minima 
        del_E = pot_o - pot
        if del_E < 0 or np.random.random() < np.exp(-del_E / T):  # It's accepting too many wrong accepts during later stages doesn't work well
            particles = offset_particles     

        #Store the lowest pottential value with coordinates
        if min_pot > pot_o: 
            print(f"Updating min_pot: {min_pot} -> {pot_o}")
            min_coords = np.copy(offset_particles)
            min_pot = pot_o
        energies = np.append(energies, pot_o)
        coords.append(np.copy(particles))
        Temps.append(T)
        
        print(iteration)
        T*=Cooling_rate #Annealling stuff
        T = max(T, min_temp) #Making minimum temps so the annealing code doesn't cool it to very small number
        iteration+=1
    
    show(min_coords, n, total_iterations, min_pot, True, False) # <- Remove if you have issues with matplotlib and directories
    print(f"for numer{n}")
    make_video(coords, n, total_iterations, min_pot, Temps, energies)
    matplotlib.pyplot.close()