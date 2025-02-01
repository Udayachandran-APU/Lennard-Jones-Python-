# Introduction
This is a monte carlo simulation of lennard jonnes particles. The goal is to optimize relative loation of particles to get the configuration with the lowest energy state. The pottential energy was computed using the [Lennard-Jones potential](https://en.wikipedia.org/wiki/Lennard-Jones_potential)

# Methods
Monte carlo method was used where the acceptance critera is based of $e^{\frac{E_a}{T}}$. Since just using the monte carloe method alone did not scale well with the number of particles, a simulated annealing technique (cooling schedule) had to be adopted where the temperature of the system is gradually reduced. This ensured that the program isn't stuck at a local minima and is more likely to find the true global minima.
A canonical (NVT) ensemble was used where number of particles, volume and temperature were kept constant. Although the simulated annealing method gradually reduces temperature, at each step we can say that the we are sampling configurations based off the canonical ensemble

In terms of other programming related methodolgy, python along with the numpy module was used for the code. To visualize the clusters, matplotlib was used. 

# Results
The lennard jonnes clusters of $5$ particles being minimized:

![Lennard-Jones Cluster](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/5_particles.gif?raw=true)

## Click on the links below to see the .gif for the respective clusters, along with calculated minimum energy 
| Particles | Particles | Particles |
|-----------|-----------|-----------|
| [2](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/2_particles.gif?raw=true) | [3](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/3_particles.gif?raw=true) | [4](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/4_particles.gif?raw=true) |
| [5](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/5_particles.gif?raw=true) | [6](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/6_particles.gif?raw=true) | [7](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/7_particles.gif?raw=true) |
| [8](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/8_particles.gif?raw=true) | [9](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/9_particles.gif?raw=true) | [10](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/10_particles.gif?raw=true) |
| [11](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/11_particles.gif?raw=true) | [12](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/12_particles.gif?raw=true) | [13](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/13_particles.gif?raw=true) |
| [14](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/14_particles.gif?raw=true) | [15](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/15_particles.gif?raw=true) | [16](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/16_particles.gif?raw=true) |
| [17](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/17_particles.gif?raw=true) | [18](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/18_particles.gif?raw=true) | [19](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/19_particles.gif?raw=true) |
| [20](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/20_particles.gif?raw=true) | [21](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/21_particles.gif?raw=true) | [22](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/22_particles.gif?raw=true) |
| [23](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/23_particles.gif?raw=true) | [24](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/24_particles.gif?raw=true) | [25](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/25_particles.gif?raw=true) |
| [26](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/26_particles.gif?raw=true) | [27](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/27_particles.gif?raw=true) | [28](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/28_particles.gif?raw=true) |
| [29](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/29_particles.gif?raw=true) | [30](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/30_particles.gif?raw=true) | [31](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/31_particles.gif?raw=true) |
| [32](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/32_particles.gif?raw=true) | [33](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/33_particles.gif?raw=true) | [34](https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/34_particles.gif?raw=true) |



