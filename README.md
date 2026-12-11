# BIS Lab Optimization Algorithms

Seven small, standalone Python demonstrations of nature-inspired optimization. The implementations are written for this project and use only the Python standard library.

## Run

Use Python 3.10 or newer. From this folder, run any script with `python <filename>.py`.

| Script | Application | Goal |
|---|---|---|
| `ga_route_optimization.py` | Delivery route | Minimize a route through five cities |
| `pso_matya_function.py` | Function optimization | Minimize the Matyas function |
| `aco_warehouse_location.py` | Warehouse placement | Choose warehouse sites close to customers |
| `cuckoo_image_threshold.py` | Image thresholding | Find a grayscale threshold with Otsu's score |
| `gwo_data_clustering.py` | Data clustering | Find cluster centers with low squared error |
| `pcga_job_scheduling.py` | Job scheduling | Minimize the completion time across machines |
| `gea_tsp.py` | Traveling Salesman Problem | Decode genes into a short city tour |

Each script prints its best solution and objective value. The datasets and parameters are examples and can be replaced with assignment data.
