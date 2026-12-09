"""viz.py – Lab 7: NumPy calculations and plots.

WHAT GOES HERE
    Functions that turn results into figures (Matplotlib) and fast array
    calculations (NumPy). Every plot: a title, axis labels with units and a
    sentence in the notebook that says what the plot shows.

EXAMPLE (reference project – basketball shots)
    grid = court_grid(shots)             NumPy 2-D array of points per shot
    plot_court(grid, figure_path(...))   heat map on a basketball court
    plot_ranking(zone_summary, ...)      bar chart: points per shot by zone
"""

# Your code from Lab 7 goes below.
import matplotlib.pyplot as plt

#we decided to add errors as an argument that shows standard deviation (we are working with the mean)
def bar_chart(labels, values, title, xlabel, ylabel, highlight=0,errors=None, path=None):
    # colours: "lightgray" for every bar, and the bar number highlight "tab:red"
    colors = ["lightgray"] * len(values)
    colors[highlight] = "tab:red"
    # make the area
    # fig and ax; the bars with the colours (keep them as bars)
    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(labels, values, color=colors, yerr=errors, capsize=4) #here we add it as an argument
    # title and axis labels – from the PARAMETERS
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, 20)    #we added this condition as our G3 always existis in [0,20]
    # above every bar its value: loop over bars and values (zip), ax.text(middle of the bar, height + 1, number)
    # the values above the bars (like in 3.3)
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 0.2, f"{value:.2f}",ha="center")
    # if path is not None → save the plot (savefig like in 3.3)
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    # show the plot (plt.show())
    return fig  # ← the inside of YOUR bar_chart from 3.4


def hist_chart(groups, title, xlabel, path=None):
    fig, ax = plt.subplots(figsize=(7, 4))
    # for every name and values in groups.items(): a histogram with bins=20, alpha=0.6, label=name
    for name, values in groups.items():
        ax.hist(values, bins=20, alpha=0.6, label=name)
    # title, x label from the parameters, y label "Count", legend
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Count")
    ax.legend()
    # save if path is given
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig
   # ← the inside of YOUR hist_chart from 3.5


def scatter_chart(x, y, title, xlabel, ylabel, path=None):
    # fig and ax; the points x, y (s=10, alpha=0.5); title and both labels from the parameters; save if path; return fig
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(x, y, s=10, alpha=0.5)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if path is not None:
        fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig  # ← the inside of YOUR scatter_chart from 3.5