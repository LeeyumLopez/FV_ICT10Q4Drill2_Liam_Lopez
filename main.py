from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    document.getElementById('output').innerHTML = " "

    boxes =  np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    sold_boxes = np.array([10, 20, 30, 40, 70, 30, 50])
    sample_graph = plt.plot(boxes, sold_boxes)
    plt.show(sample_graph)

    plt.title("Amount of Neurons lost by Doomscrolling")
    plt.xlabel('Days of Doomscrolling')
    plt.ylabel('Number of Neurons (in billions)')