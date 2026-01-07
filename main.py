import cv2
import matplotlib.pyplot as plt
import numpy as np
import random

K = 45

if __name__ == "__main__": 
    name = "truman"
    src = cv2.imread(f"{name}.jpg")
    
    # each index of the image contains the rgb values. 
    img = cv2.cvtColor(src, cv2.COLOR_BGR2RGB)
    h = img.shape[0]
    w = img.shape[1]

    
    # uses K mean clustering to find the most dominant colors, and then replace pixels color based on their cluster
    converged = False
    centroids = []
    for i in range(K):
        y = random.randint(0, h-1)
        x = random.randint(0, w-1)
        centroids.append(img[y][x])
    
    # Flatten, float 32 to be more computationally efficient
    img = img.reshape((-1,3)).astype(np.float32)
    
    centroids = np.array(centroids)
    
    clusters = []
    i = 0
    while not converged:
        # shape is (h, w, # of centroids), for how close it is to each centroid
        distances = np.sum((img[:, np.newaxis] - centroids)**2, axis = 2)
        # shape is (h, w) for index of closest centroid of each point
        closest_index = np.argmin(distances, axis = 1)
        
        # Calculate all new centroids
        new_centroids = []
        for i in range(K):
            cluster = img[closest_index == i]
                    
            if len(cluster) > 0:
                new_centroids.append(cluster.mean(axis=0))
            else:
                new_centroids.append(centroids[i])



        new_centroids = np.array(new_centroids)
        
        # Iterate the centroids, or when it moves a very small amount it converges
        if np.allclose(new_centroids, centroids, atol = 0.01):
            converged = True
        else:
            centroids = new_centroids
            i += 1
            
    print(i)
    # uint8 is 256, convert float back to color
    centroids = centroids.astype(np.uint8)
    img = centroids[closest_index]
    img = img.reshape((h,w,3))
    
    
    
    BRG_img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.imwrite(f"{name}_k={K}.jpg", BRG_img)
    
    plt.imshow(img)
    plt.axis('off')
    plt.show()
    