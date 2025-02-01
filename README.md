# Introduction
This is a monte carlo simulation of lennard jonnes particles. The goal is to optimize relative loation of particles to get the configuration with the lowest energy state. The pottential energy was computed using the [Lennard-Jones potential](https://en.wikipedia.org/wiki/Lennard-Jones_potential)

# Methods
Monte carlo method was used where the acceptance critera is based of $e^{\frac{E_a}{T}}$. Since just using the monte carloe method alone did not scale well with the number of particles, a simulated annealing technique (cooling schedule) had to be adopted where the temperature of the system is gradually reduced. This ensured that the program isn't stuck at a local minima and is more likely to find the true global minima.
A canonical (NVT) ensemble was used where number of particles, volume and temperature were kept constant. Although the simulated annealing method gradually reduces temperature, at each step we can say that the we are sampling configurations based off the canonical ensemble

In terms of other programming related methodolgy, python along with the numpy module was used for the code. To visualize the clusters, matplotlibi was used. 

# Results
The lennard jonnes clusters being optimized for $n$ particles are shown 
<p float="left">
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/2_particles.gif?raw=true" width="49%"/>
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/3_particles.gif?raw=true" width="49%"/>
</p>
<p float="left">
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/4_particles.gif?raw=true" width="49%"/>
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/5_particles.gif?raw=true" width="49%"/>
</p>
<p float="left">
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/6_particles.gif?raw=true" width="49%"/>
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/7_particles.gif?raw=true" width="49%"/>
</p>
<p float="left">
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/8_particles.gif?raw=true" width="49%"/>
  <img src="https://github.com/Udayachandran-APU/Lennard-Jones-Python-/blob/numpy/Statistical/images/9_particles.gif?raw=true" width="49%"/>
</p>


