import streamlit as st
from interface.explore_dataset import display_explore_dataset
from functions.data_processing import load_data, filter_songs


if __name__ == "__main__":
    display_explore_dataset()

