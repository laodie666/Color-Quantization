# Color Quantization using K means clustering

https://en.wikipedia.org/wiki/Color_quantization

https://en.wikipedia.org/wiki/K-means_clustering


Color quantization simplifies an image down to having only K distinct colors. This is achieved in this implementation by using K means clustering over all the colors of the image. 

# Example: Flower

Original image: 

<img width="201" height="251" alt="image" src="https://github.com/user-attachments/assets/561f07ee-19de-4a81-b3fb-58c95bcfb4f2" />


K = 2:

<img width="201" height="251" alt="image" src="https://github.com/user-attachments/assets/0f832de8-2954-4bb2-aa65-362a23a98a29" />


K = 4:

<img width="201" height="251" alt="image" src="https://github.com/user-attachments/assets/7381b61b-73dc-49b6-9e2e-5898172e8f2a" />

K = 16:

<img width="201" height="251" alt="image" src="https://github.com/user-attachments/assets/87431242-108a-4781-b2ba-c03f88e75c45" />


# Example: Truman

One limitation with K clustering is that clusters are often of similar sizes, thus distinct colors that takes up small portion of the skin are harder to be represented due to the centroid of the cluster being dragged away from the outliers. 
This can be seen by Truman's skin color being much more bluish. 

Original image: 

<img width="529" height="648" alt="image" src="https://github.com/user-attachments/assets/bf3d40aa-e32b-41e8-bb50-d7838016bef8" />


K = 2:

<img width="529" height="648" alt="image" src="https://github.com/user-attachments/assets/428c2344-d13d-43f1-93ca-c4454f9b67ec" />


K = 8:

<img width="529" height="648" alt="image" src="https://github.com/user-attachments/assets/cac81638-3df9-4a09-b270-48e65534f904" />


K = 45:

<img width="529" height="648" alt="image" src="https://github.com/user-attachments/assets/a96acc7a-0263-4922-b5a2-5636f99d9782" />
