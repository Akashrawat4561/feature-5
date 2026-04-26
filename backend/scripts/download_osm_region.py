import osmnx as ox
import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('place', help='Place name, e.g., "San Francisco, California"')
    args = parser.parse_args()

    G = ox.graph_from_place(args.place, network_type='drive')
    ox.save_graphml(G, f"{args.place.replace(',', '').replace(' ', '_')}.graphml")
    print(f"Graph saved.")
