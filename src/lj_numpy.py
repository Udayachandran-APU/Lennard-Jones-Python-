#Show energies graph
import csv, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter


box_size = 450 #volume  <- You might have to reduce to like 250 for smaller number of particles so they converge faster
ep = 1 #minimum pottential in u-units (uday-units)
sig = 100 #distance in u-units where pottential is zero
offset_limit = 5 #step size

def spawn_particles(n):
    particles = np.random.uniform(0,box_size, size=(n,3)) #I'm using uniform here cause it supposidly spawns then unfiromly 
    particles = particles.astype(np.float64)
    return particles


def random_offset(particles, iteration, total_iterations):
    particles_copy = np.copy(particles)
    shape = particles.shape
    offset_amt = max(0.5, offset_limit * np.exp(- iteration / (0.2* total_iterations)))
    offset_particles =  particles_copy + np.random.uniform(-offset_amt, offset_amt, size=shape)
    offset_particles = offset_particles.clip(0, box_size) 
    return offset_particles


def dist_pot(particles):
    #We are taking a 2d array, taking only the first row and making a nxn array where the rows are repeating. By doing this we can perform operations with it such as finding distance and pottential and shit
    difference = particles[:, np.newaxis] - particles #broadcasted array 
    distances = np.sqrt(np.sum(difference ** 2, axis=-1)) #credits: https://stackoverflow.com/a/78032444
    np.fill_diagonal(distances, np.inf)
    pots = 4* ep * ((sig/distances)**12 - (sig/distances)**6)
    np.fill_diagonal(distances, 0)
    pot = np.sum(pots)/2
    return pots, pot


def show(particles, n, steps, pot_min, save=False, show=True):
    file_name = f"./images/{n}_particles.jpg"
    if not os.path.exists("./images"):
        os.mkdir("./images")

    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    ax.set_title(f"Mininima of {pot_min:.2f} for {n} particles at {steps} steps")
    ax.scatter(particles[:,0], particles[:,1],particles[:, 2])
    ax.set_xlim([0, box_size])
    ax.set_ylim([0, box_size])
    ax.set_zlim([0, box_size])
    ax.text2D(0.01, 0.01, f"v: {box_size}\n", transform=ax.transAxes, fontsize=10)

    if save is True: plt.savefig(file_name) 
    if show is True: plt.show()

def make_video(coords, n, steps, pot_min, T, nrg):
    if not os.path.exists("./images"):
        os.mkdir("./images")
    
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")

    metadata =  dict(title="Movie", artist="Udayachandran")
    writer = PillowWriter(fps=15, metadata=metadata)
    
    downsample_factor = 100
    coords = coords[::downsample_factor] #downsample
    print(f"making gif...")
    with writer.saving(fig, f"./images/{n}_particles.gif", 200):
        for i, coord in enumerate(coords):
            ax.clear()
            ax.set_title(f"Minima of {pot_min:.2f} for {n} particles at {steps} steps")
            ax.scatter(coord[:,0], coord[:,1], coord[:, 2])
            
            ax.set_xlim([0, box_size])
            ax.set_ylim([0, box_size])
            ax.set_zlim([0, box_size])
            i *= downsample_factor
            ax.text2D(0.95, 0.05, f"Step: {i}", transform=ax.transAxes, fontsize=12, color="red")
            ax.text2D(0.01, 0.01, f"v: {box_size}\n t:{T[i]:.5f}\n energies:{nrg[i]:.5f}", transform=ax.transAxes, fontsize=10)
            writer.grab_frame()

def write_to_csv(pot, pot_o, min_pot):
    data = [pot, pot_o, min_pot]
    file_name = "./csv_files/lj_numpy.csv"
    if not os.path.exists("./csv_files"):
        os.mkdir("./csv_files")
    with open(file_name, 'a', newline='\n') as csvfile:
        writer = csv.writer(csvfile, delimiter=',')
        writer.writerow(data)


if __name__ == "__main__":
    #number of particles and iterations
    n = 22
    particles = spawn_particles(n) # <- change number of particles here
    total_iterations = 50000 # <- change total iterations here
    
    #temperature stuff
    T = 2
    min_temp = 0.05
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
    make_video(coords, n, total_iterations, min_pot, Temps, energies)
    #plt.figure()
    #plt.plot(energies)
    #plt.ylim(min_pot, min_pot + 0.2)
    #plt.show()
