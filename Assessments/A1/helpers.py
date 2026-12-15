import pandas as pd

# %% filtering the dataframe for null values based on the columns
def filtering_null_values(df, columns):
    """
    This function filters the dataframe for null values based on the columns provided.
    
    Parameters:
    df (pd.DataFrame): The dataframe to filter.
    columns (list): List of column names to check for null values.
    
    Returns:
    pd.DataFrame: Filtered dataframe with rows containing null values in the specified columns.
    """
    return df[df[columns].isna() == True]

# %% showing the percentage of null values in the dataframe
def showing_null_percentage(df):
    """
    This function shows the percentage of null values in the dataframe.
    
    Parameters:
    df (pd.DataFrame): The dataframe to analyze.
    
    Returns:
    pd.DataFrame: Dataframe containing columns and their corresponding percentage of null values.
    """
    isna_pct = (df.isna().mean() * 100).round(2).sort_values(ascending=False)
    df_isna = pd.DataFrame({'column_name': isna_pct.index, 'percentage': isna_pct.values})
    return df_isna[df_isna['percentage'] > 0]
# %%

from enum import Enum

class GENRES(Enum):
    COMEDY = 'Comedy'
    DRAMA = 'Dramas'
    HORROR = 'Horror'
    THRILLER = 'Thriller'
    ROMANCE = 'Romance'
    ACTION_AND_ADVENTURE = 'Action & Adventure'
    SI_FI_FANTASY = 'Sci-Fi & Fantasy'
    DOCUMENTARY = 'Documentary'
    ANIME = 'Anime'
    KIDS_FAMILY = 'Kids & Family'
    CLASSIC_CULT = 'Classic & Cult'
    STANDUP_TALK_SHOWS = 'Stand-Up & Talk Shows'
    INTERNATIONAL = 'International'
    BRITISH = 'British'
    KOREAN = 'Korean'
    SPANISH = 'Spanish'
    CRIME = 'Crime'
    MYSTERY = 'Mystery'
    REALITY = 'Reality'
    TEEN = 'Teen'
    INDEPENDANT = 'Independent'
    SPORTS = 'Sports'
    LGBTQ = 'LGBTQ'
    MUSICAL = 'Musicals'
    FAITH_SPIRITUALITY = 'Faith & Spirituality'
    OTHER = 'Other'


GENRE_MAP = {
    'Dramas': GENRES.DRAMA, 'TV Dramas': GENRES.DRAMA,
    'Comedies': GENRES.COMEDY, 'TV Comedies': GENRES.COMEDY,
    'Horror Movies': GENRES.HORROR, 'TV Horror': GENRES.HORROR,
    'Thrillers': GENRES.THRILLER, 'TV Thrillers': GENRES.THRILLER,
    'Romantic Movies': GENRES.ROMANCE, 'Romantic TV Shows': GENRES.ROMANCE,
    'Action & Adventure': GENRES.ACTION_AND_ADVENTURE, 'TV Action & Adventure': GENRES.ACTION_AND_ADVENTURE,
    'Sci-Fi & Fantasy': GENRES.SI_FI_FANTASY, 'TV Sci-Fi & Fantasy': GENRES.SI_FI_FANTASY,
    'Documentaries': GENRES.DOCUMENTARY, 'Docuseries': GENRES.DOCUMENTARY,'Science & Nature TV': GENRES.DOCUMENTARY,
    'Anime Features': GENRES.ANIME, 'Anime Series': GENRES.ANIME,
    'Children & Family Movies': GENRES.KIDS_FAMILY, "Kids' TV": GENRES.KIDS_FAMILY,
    'Classic Movies': GENRES.CLASSIC_CULT, 'Cult Movies': GENRES.CLASSIC_CULT, 'Classic & Cult TV': GENRES.CLASSIC_CULT,
    'Stand-Up Comedy': GENRES.STANDUP_TALK_SHOWS, 'Stand-Up Comedy & Talk Shows': GENRES.STANDUP_TALK_SHOWS,
    'International Movies': GENRES.INTERNATIONAL, 'International TV Shows': GENRES.INTERNATIONAL,
    'British TV Shows': GENRES.BRITISH, 'Korean TV Shows': GENRES.KOREAN, 'Spanish-Language TV Shows': GENRES.SPANISH,
    'Crime TV Shows': GENRES.CRIME, 'TV Mysteries': GENRES.MYSTERY, 'Reality TV': GENRES.REALITY,
    'Teen TV Shows': GENRES.TEEN,
    'Independent Movies': GENRES.INDEPENDANT, 'LGBTQ Movies': GENRES.LGBTQ, 'Sports Movies': GENRES.SPORTS,
    'Music & Musicals': GENRES.MUSICAL, 'Faith & Spirituality': GENRES.FAITH_SPIRITUALITY,
    'Movies': GENRES.OTHER, 'TV Shows': GENRES.OTHER,
}

def clean_genre_list(listed_in):
    """
        This function shows converts the old version of genres to the new and cleaner version and removed the unncessary type of the observation.
        
        Parameters:
        listed_in: The categories of observations.
        
        Returns:
        new version of the listed_in which is more clean and readable without using duplicas for both tv shows and movies.
    """
    new = []
    for old in listed_in.split(', '):
        genre = GENRE_MAP[old].value
        if genre not in new:        
            new.append(genre)
    return ', '.join(new)

# %%
