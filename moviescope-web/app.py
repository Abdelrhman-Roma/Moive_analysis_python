from html import escape
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="MovieScope", layout="wide")
DATA = Path(__file__).resolve().parents[1] / "data" / "processed"
PAGES = ["Overview", "Movie Explorer", "Research Findings"]


@st.cache_data
def load_data():
    movies = pd.read_csv(DATA / "tmdb_movies_feature_engineered.csv", low_memory=False)
    probability = pd.read_csv(DATA / "person6_probability_tables.csv")
    probability["Probability"] = probability["Probability"].fillna(probability["P"])
    tests = pd.read_csv(DATA / "person7_test_results.csv")
    return movies, probability, tests


@st.cache_data
def genre_pca(movies, genre_columns):
    indicators = StandardScaler().fit_transform(movies[genre_columns].fillna(0))
    model = PCA(n_components=2)
    coordinates = model.fit_transform(indicators)
    points = movies[["title", "vote_average"]].copy()
    points["PC1"], points["PC2"] = coordinates.T
    return points, model.explained_variance_ratio_.sum()


def money(value):
    if pd.isna(value):
        return "—"
    sign = "-" if value < 0 else ""
    for scale, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(value) >= scale:
            return f"{sign}${abs(value) / scale:,.2f}{suffix}"
    return f"{sign}${abs(value):,.0f}"


PALETTE = {"blue": "#82aaff", "gold": "#f5c66d", "mint": "#65cabb"}
SCALE = ["#2c436a", "#709de8", "#f6c675"]


def chart(figure, key, height=280):
    figure.update_layout(
        height=height,
        font=dict(color="#c1cddd", size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=8, r=22, t=16, b=14),
        bargap=0.21,
        title=None,
    )
    figure.update_xaxes(gridcolor="#253348", zeroline=False, automargin=True)
    figure.update_yaxes(gridcolor="#253348", zeroline=False, automargin=True)
    st.plotly_chart(figure, key=key, config={"displayModeBar": False})


def heading(title, note=""):
    st.markdown(
        f'<div class="ms-panel-title">{escape(title)}</div>'
        f'<div class="ms-panel-note">{escape(note)}</div>' if note else
        f'<div class="ms-panel-title">{escape(title)}</div>',
        unsafe_allow_html=True,
    )


def cards(items):
    markup = "".join(
        f'<div class="ms-metric"><span>{escape(label)}</span><strong>{escape(value)}</strong></div>'
        for label, value in items
    )
    st.markdown(f'<div class="ms-metrics">{markup}</div>', unsafe_allow_html=True)


try:
    movies, probabilities, tests = load_data()
except FileNotFoundError as error:
    st.error(f"A project CSV is missing from data/processed: {Path(error.filename).name}")
    st.stop()

genre_columns = [column for column in movies if column.startswith("genre_")]
genres = {
    column.removeprefix("genre_").replace("_", " ").title(): column
    for column in genre_columns
}

st.markdown(f"<style>{Path(__file__).with_name('visual.css').read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True)
st.markdown('<div class="ms-brand"><span class="ms-mark"></span>MovieScope</div>', unsafe_allow_html=True)
page = st.segmented_control("Dashboard page", PAGES, default=PAGES[0], label_visibility="collapsed")
page = page or PAGES[0]

if page == "Overview":
    st.markdown(
        '<div class="ms-hero"><p class="ms-source">TMDB MOVIE DATA</p>'
        '<h1>Movie analytics</h1>'
        '<p>Explore audience ratings, genres, and box-office performance.</p></div>',
        unsafe_allow_html=True,
    )
    cards([
        ("Movies", f"{len(movies):,}"),
        ("Average rating", f"{movies['vote_average'].mean():.2f} / 10"),
        ("Average reported budget", money(movies["budget"].mean())),
        ("Average reported revenue", money(movies["revenue"].mean())),
    ])

    st.markdown('<div class="ms-section">Box office</div>', unsafe_allow_html=True)
    left, right = st.columns([1.25, 1])
    with left, st.container(border=True, key="panel-finance"):
        heading("Budget vs. revenue", "Reported figures in USD")
        comparable = movies.loc[(movies.budget > 0) & (movies.revenue > 0)]
        figure = px.scatter(comparable, x="budget", y="revenue", hover_name="title",
                            opacity=0.52, labels={"budget": "Budget", "revenue": "Revenue"},
                            color_discrete_sequence=[PALETTE["blue"]])
        figure.update_traces(marker=dict(size=5))
        figure.update_xaxes(tickprefix="$")
        figure.update_yaxes(tickprefix="$")
        chart(figure, "finance", 300)
    with right, st.container(border=True, key="panel-ranking"):
        heading("Top 10 movies")
        ranking = st.segmented_control("Ranking", ["Revenue", "Estimated profit"],
                                       default="Revenue", label_visibility="collapsed") or "Revenue"
        column = {"Revenue": "revenue", "Estimated profit": "profit"}[ranking]
        top = movies.nlargest(10, column).sort_values(column)
        figure = px.bar(top, x=column, y="title", orientation="h",
                        labels={column: f"{ranking} (USD)", "title": "Movie"},
                        color_discrete_sequence=[PALETTE["gold"]])
        figure.update_yaxes(title=None, showgrid=False)
        figure.update_xaxes(tickprefix="$")
        chart(figure, "top", 261)

    st.markdown('<div class="ms-section">Audience &amp; genres</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left, st.container(border=True, key="panel-ratings"):
        heading("Ratings distribution", "Number of movies at each rating")
        figure = px.histogram(movies, x="vote_average", nbins=30,
                              labels={"vote_average": "Rating / 10"},
                              color_discrete_sequence=[PALETTE["blue"]])
        chart(figure, "ratings")
    with right, st.container(border=True, key="panel-genres"):
        heading("Most common genres", "Movies can belong to multiple genres")
        counts = movies[genre_columns].sum().nlargest(10).sort_values()
        counts.index = [name.removeprefix("genre_").replace("_", " ").title() for name in counts.index]
        figure = px.bar(x=counts.values, y=counts.index, orientation="h",
                        labels={"x": "Movies"}, color_discrete_sequence=[PALETTE["mint"]])
        figure.update_yaxes(title=None, showgrid=False)
        chart(figure, "genres")

elif page == "Movie Explorer":
    st.header("Movie Explorer")
    left, right = st.columns([2, 1])
    query = left.text_input("Movie title", placeholder="Try Avatar")
    genre = right.selectbox("Genre", ["All genres", *sorted(genres)])
    matches = movies.loc[movies.title.str.contains(query.strip(), case=False, regex=False, na=False)]
    if genre != "All genres":
        matches = matches.loc[matches[genres[genre]].eq(1)]

    result_label = "movie" if len(matches) == 1 else "movies"
    st.caption(f"{len(matches):,} {result_label} found")
    if matches.empty:
        st.info("No movies match your search.")
    else:
        details = matches[["title", "release_year", "vote_average", "vote_count",
                           "budget", "revenue", "profit", "roi_pct"]].copy()
        details["release_year"] = details["release_year"].astype("Int64")
        for column in ("budget", "revenue", "profit"):
            details[column] = details[column].map(money)
        details["roi_pct"] = details["roi_pct"].map(lambda value: "—" if pd.isna(value) else f"{value:,.1f}%")
        details.columns = ["Movie", "Year", "Rating / 10", "Votes", "Budget",
                           "Revenue", "Est. profit", "ROI"]
        st.dataframe(details, hide_index=True)
        csv = matches.to_csv(index=False).encode("utf-8-sig")
        st.download_button("Download filtered CSV", csv, "MovieScope_Movies_Data.csv", "text/csv")

else:
    st.header("Research Findings")
    topic = st.selectbox("Analysis", ["Probability", "Hypothesis testing", "Genre PCA"])
    if topic == "Probability":
        st.subheader("High rating and revenue probabilities")
        overall = probabilities.loc[probabilities.Table.eq("Overall")].set_index("Event")["Probability"]
        metrics = st.columns(3)
        for card, label, event in zip(
            metrics, ["High rating", "High revenue", "Both"],
            ["P(High Rating)", "P(High Revenue)", "P(High Rating AND High Revenue)"],
        ):
            card.metric(label, f"{overall[event]:.2%}")
        group = st.selectbox("Breakdown", ["High rating by genre", "High revenue by genre",
                                          "High revenue by budget group"])
        table, category = {
            "High rating by genre": ("P(High Rating | Genre)", "Genre"),
            "High revenue by genre": ("P(High Revenue | Genre)", "Genre"),
            "High revenue by budget group": ("P(High Revenue | Budget group)", "Budget group"),
        }[group]
        rows = probabilities.loc[probabilities.Table.eq(table)].sort_values("Probability")
        figure = px.bar(rows, x="Probability", y=category, orientation="h",
                        color_discrete_sequence=[PALETTE["blue"]])
        figure.update_xaxes(tickformat=".0%")
        chart(figure, "probability")
    elif topic == "Hypothesis testing":
        st.subheader("Hypothesis testing")
        st.dataframe(tests, hide_index=True)
        figure = px.bar(tests, y="Test", x="t", color="Decision", orientation="h",
                        labels={"t": "Welch t-statistic"}, color_discrete_sequence=[PALETTE["mint"]])
        chart(figure, "tests")
    else:
        st.subheader("Genre PCA")
        points, variance = genre_pca(movies, genre_columns)
        st.caption(f"PC1 and PC2 explain {variance:.1%} of the variance in the scaled genre indicators.")
        figure = px.scatter(points, x="PC1", y="PC2", hover_name="title",
                            color="vote_average", opacity=0.6,
                            labels={"vote_average": "Rating / 10"}, color_continuous_scale=SCALE)
        chart(figure, "pca")
