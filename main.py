from drafter import *
from dataclasses import dataclass
from bakery import assert_equal

set_website_title("Music Library Creator")
set_site_information(
    author = "Dawson Brown",
    description = "This website allows you to create songs, playlists, and add songs to the playlists you make.",
    sources = ["https://www.digitalocean.com/community/tutorials/python-convert-time-hours-minutes-seconds",
               "https://drafter-edu.github.io"],
    planning = ["Ideation-Phase.pdf", "Design-Phase.pdf", "Feedback-Phase.pdf", "Update-Phase.pdf"],
    links = ["https://github.com/DBrownDHen/CISC108-Music-Library"]
)
hide_debug_information()
set_website_framed(False)
set_website_style("98")

GENRES = [
    "Alternative",
    "Blues",
    "R&B",
    "Books & Spoken",
    "Children's Music",
    "Classical",
    "Country",
    "Dance",
    "Easy Listening",
    "Electronic",
    "Fitness & Workout",
    "Folk",
    "Game",
    "Game Soundtrack",
    "Hip-Hop/Rap",
    "Holiday",
    "House",
    "Industrial",
    "Jazz",
    "Jungle",
    "Metal",
    "New Age",
    "Original Score",
    "Pop",
    "Religious",
    "Rock",
    "Singer/Songwriter",
    "Soundtrack",
    "Soul",
    "Techno",
    "Trance",
    "Unclassified",
    "Video Game",
    "World"
    ]

@dataclass
class Song:
    """
    The data pertaining to one specific song.

    Attributes:
        name (str): The unique name of the song.
        artist (str): The names of the artists who composed the song.
        duration (int): The total length of the song in seconds.
        genre (str): The given genre of the song. Selected from a list of genres.
    """
    name: str
    artist: str
    duration: int
    genre: str

@dataclass
class Playlist:
    """
    The data that is associated with a playlist.

    Attributes:
        name (str): The unique name of the playlist.
        songs (list[Song]): The list of songs that are in the playlist.
    """
    name: str
    songs: list[Song]

@dataclass
class State:
    """
    The website data, which stores all of the created playlists and the songs within those playlists.

    Attributes:
        playlists (list[Playlist]): The list of all the playlists the user has made, including the
        default playlist that stores every song that has been created.
        current_playlist (Playlist): The instance of the playlist that is currently being viewed or used.
        current_song (Song): The instance of the song that is currently being viewed or used.
        status (str): A displayed message that changes depending on certain actions. Used to
        communicate the result of specific processes in the website to the user.
    """
    playlists: list[Playlist]
    current_playlist: Playlist
    current_song: Song
    status: str

def check_format(times: list[str]) -> bool:
    """
    This function determines if a given list of strings is properly formatted
    in time code (00:00:00).

    Args:
        times (list[str]): A list of numbers, each representing a value for the hours,
        minutes, and seconds.

    Returns:
        bool: The evaluation of the given times. Is true if the strings are formatted correctly,
        and false otherwise.
    """
    formatted_properly = True
    if len(times) > 3:
        formatted_properly = False
    if len(times) == 3:
        for i, time in enumerate(times):
            if i != 0:
                if not len(time) <= 2:
                    formatted_properly = False
            if not time.isdigit():
                formatted_properly = False
    else:
        for time in times:
            if not (len(time) <= 2 and time.isdigit()):
                formatted_properly = False
    return formatted_properly

def time_to_seconds(time: str) -> int:
    """
    This function converts a given time into its total number of seconds.

    Args:
        time (str): A given time in the format 00:00:00. 

    Returns:
        int: The total number of seconds in the given time.
    """
    total_seconds = 0
    if time:
        times = time.split(":")
        if check_format(times) == False:
            return None
        if len(times) == 3:
            if times[0]:
                total_seconds += int(times[0]) * 3600
            total_seconds += int(times[1]) * 60
            total_seconds += int(times[2])
        elif len(times) == 2:
            if times[0]:
                total_seconds += int(times[0]) * 60
            total_seconds += int(times[1])
        elif len(times) == 1:
            total_seconds += int(times[0])
        return total_seconds
    return None

def seconds_to_time(seconds: int) -> str:
    """
    This function is essentially the inverse of "time_to_seconds."
    It converts a number of seconds into a readable time.

    Args:
        seconds (int): A given number of seconds. 

    Returns:
        str: The same amount of time in hours, minutes, and seconds. Formatted in 00:00:00.
    """
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60
    if seconds < 10:
        string_seconds = "0" + str(seconds)
    else: string_seconds = str(seconds)
    if hours == 0:
        if minutes == 0:
            return "00:" + string_seconds
        return str(minutes) + ":" + string_seconds
    if minutes < 10:
        return str(hours) + ":0" + str(minutes) + ":" + string_seconds
    else:
        return str(hours) + ":" + str(minutes) + ":" + string_seconds

def find_playlist(state: State, target_name: str) -> int:
    """
        This function uses a given playlist name, searches the list of created playlists,
        and returns the index of the specified playlist.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            target_name (str): The name of the playlist that is being searched for
            in the list of playlists.

        Returns:
            int: The index of the given playlist, if it is found in the state's list of playlists.
            If it is not found, then it does not exist, and the value -1 is returned instead.
    """
    location = -1
    for i, playlist in enumerate(state.playlists):
        if playlist.name == target_name:
            location = i
            return location
    return location

def find_song(state: State, target_song: str) -> int:
    """
        This function uses a given song name, searches the list of songs in a playlist,
        and returns the index of the specified song.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            target_song (str): The name of the song that is being searched for
            in a playlist.

        Returns:
            int: The index of the given song, if it is found in the playlist.
            If it is not found, then it does not exist, and the value -1 is returned instead.
    """
    location = -1
    for i, song in enumerate(state.current_playlist.songs):
        if song.name == target_song:
            location = i
            return location
    return location

def song_in_playlist(playlist: Playlist, target_song: Song) -> bool:
    """
        This function determines whether a given song is present in a given playlist.

        Args:
            playlist (Playlist): The playlist to search through.
            target_song (Song): The instance of a song (and its associated data) that is being
            searched for.

        Returns:
            bool: Whether or not the specified song is found in a given playlist.
    """
    present = False
    for song in playlist.songs:
        if song.name == target_song.name:
            present = True
            return present
    return present

def create_playlists(playlists: list[Playlist]) -> PageContent:
    """
        This function creates the page structure that contains the user's created
        playlists.

        Args:
            playlists (list[Playlist]): The playlists to structure.

        Returns:
            PageContent: The table of playlists that will be displayed on the website.
    """
    list = []
    for playlist in playlists:
        list.append(
            Div(
                Row(
                    playlist.name,
                    Button("Details", "playlist_details", [Argument("playlist_name", playlist.name)]),
                    style_gap="150px", style_justify_content="space-between"),
                )
            )
    return Table(list, "")

def show_available_playlists(state: State) -> PageContent:
    """
        This function creates the page structure that shows the available playlists to
        add a song to.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            PageContent: The table of available playlists that will be displayed on the website.
    """
    list = []
    for playlist in state.playlists:
        if not song_in_playlist(playlist, state.current_song):
            list.append(
                Div(
                    Row(
                        playlist.name,
                        Button("Add", "add_song_to_playlist", [Argument("playlist_name", playlist.name)]),
                        style_gap="150px", style_justify_content="space-between"), 
                    )
                )
    if list:
        return Table(list, "")
    else:
        return "No playlists available."

def create_song_list(playlist: Playlist) -> PageContent:
    """
        This function creates the page structure that shows all the songs in a playlist.

        Args:
            playlist (Playlist): The playlist whose songs will be displayed on the page.
            
        Returns:
            PageContent: The table of playlist songs that will be displayed on the website.
    """
    list = []
    if playlist.songs:
        for song in playlist.songs:
            list.append(
                [
                    song.name,
                    seconds_to_time(song.duration),
                    Button("Details", "song_details", [Argument("song_name", song.name)]),
                    #style_gap="150px", style_justify_content="space-between")
                    ])
                #Div(Row(
                #    
                 #   )
                #)
        return Table(list, "")
    return ["There are no songs in this playlist."]

@route
def index(state: State) -> Page:
    """
        This function serves as the homepage for the website. It shows all of the user's
        playlists, and gives the user the option to create new songs and playlists.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The content on the website.
    """
    state.current_playlist = None
    state.current_song = None
    playlists = create_playlists(state.playlists)
    if state.status:
        return Page(
        state,
        [
            Header("Music Library"),
            state.status,
            Div(playlists),
            Button("Create Playlist", "create_playlist"),
            Button("Create Song", "create_song"),
        ],)
    else:
        return Page(
        state,
        [
            Header("Music Library"),
            Div(playlists),
            Button("Create Playlist", "create_playlist"),
            Button("Create Song", "create_song"),
        ],)

@route
def create_playlist(state: State) -> Page:
    """
        This function allows the user to enter the details of a new playlist.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The content on the website.
    """
    return Page(
        state,
        [
            Header("Create New Playlist"),
            Row("Name:", TextBox("playlist_name", "")),
            Button("Create", "evaluate_playlist"),
            Button("Cancel", "cancel")
        ],
        )

@route
def evaluate_playlist(state: State, playlist_name: str) -> Page:
    """
        This function determines whether a given playlist is allowed to be created based
        on some rules and guidelines.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            playlist_name (str): The name of the new playlist that is being evaluated.

        Returns:
            Page: The page that the user is sent to, which depends on the result of the evaluation.
            If there is an issue with the new playlist, the playlist is not made, and the user is
            sent to the website's homepage. Otherwise, the playlist is created.
    """
    playlist_exists = False
    for playlist in state.playlists:
        if playlist.name == playlist_name:
            playlist_exists = True
    if playlist_exists:
        state.status = "A playlist with this name already exists. Please try again."
        return index(state)
    elif not playlist_name:
        state.status = "Playlist must have a name. Please try again."
        return index(state)
    else:
        new_playlist = Playlist(playlist_name, [])
        return add_playlist(state, new_playlist)

@route
def add_playlist(state: State, new_playlist: Playlist) -> Page:
    """
        This function creates a new valid playlist, and then returns the user to the website homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            new_playlist (Playlist): The new playlist instance that is being created.
        
        Returns:
            Page: The page that the user is sent to, which is the website's homepage.
    """
    state.playlists.append(new_playlist)
    state.status = "New Playlist Successfully Created!"
    return index(state)

@route
def create_song(state: State) -> Page:
    """
        This function allows the user to enter the details of a new song.

        Args:
            state (State): The state of the website and the values carried over from page to page.
        
        Returns:
            Page: The content on the website.
    """
    return Page(
        state,
        [
            Header("Create New Song"),
            Row("Name:", TextBox("song_name", "")),
            Row("Artists:", TextBox("song_artists", "")),
            Row("Duration:", TextBox("song_duration", ""), "(00:00:00)"),
            Row("Genre:", SelectBox("song_genre", GENRES, "Unclassified")),
            Button("Create", "evaluate_song"),
            Button("Cancel", "cancel")
        ],
        )

@route
def invalid_song(state: State,
                  song_name: str,
                  song_artists: str,
                  song_duration: str,
                  song_genre: str) -> Page:
    """
        Similar to the "create_song" route, this function allows the user to
        fix any of the details of a new song that returned to be invalid.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            song_name (str): The given name of the new song.
            song_artists (str): The given artists of the new song.
            song_duration (str): The given duration of the new song.
            song_genre (str): The given genre of the new song.
        
        Returns:
            Page: The content on the website.
    """
    return Page(
        state,
        [
            Header("Create New Song"),
            state.status,
            Row("Name:", TextBox("song_name", song_name)),
            Row("Artists:", TextBox("song_artists", song_artists)),
            Row("Duration:", TextBox("song_duration", song_duration), "(00:00:00)"),
            Row("Genre:", SelectBox("song_genre", GENRES, song_genre)),
            Button("Create", "evaluate_song"),
            Button("Cancel", "cancel")
        ],
        )

@route
def evaluate_song(state: State,
                  song_name: str,
                  song_artists: str,
                  song_duration: str,
                  song_genre: str) -> Page:
    """
        This function determines whether a given song is allowed to be created based
        on some rules and guidelines.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            The values for the following arguments were passed from the "create_song" function:
                song_name (str): The given name of the new song that is being evaluated.
                song_artists (str): The given artists of the new song that is being evaluated.
                song_duration (str): The given duration of the new song that is being evaluated.
                song_genre (str): The given genre of the new song that is being evaluated.

        Returns:
            Page: The page that the user is sent to, which depends on the result of the evaluation.
            If there is an issue with the new song, the song is not made, and the user is
            sent to the website's homepage. Otherwise, the song is created.
    """
    song_exists = False
    for song in state.playlists[0].songs:
        if song.name == song_name:
            song_exists = True
    if song_exists:
        state.status = "A song with this name already exists. Please try again."
    elif not song_name.strip():
        state.status = "Song must have a name. Please try again."
    elif not song_artists.strip():
        state.status = "Song artists cannot be empty. Please try again."
    elif not song_duration:
        state.status = "Song duration cannot be empty. Please try again."
    elif time_to_seconds(song_duration) == None:
        state.status = "Song duration must be formatted properly (00:00:00). Please try again."
    else:
        new_song = Song(
            song_name, song_artists, time_to_seconds(song_duration), song_genre
        )
        return add_song(state, new_song)
    return invalid_song(state, song_name, song_artists, song_duration, song_genre)

@route
def add_song(state: State, new_song: Song) -> Page:
    """
        This function creates a new valid song, and then returns the user to the website homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            new_song (Song): The new song instance that is being created.
        
        Returns:
            Page: The page that the user is sent to, which is the website's homepage.
    """
    state.playlists[0].songs.append(new_song)
    state.status = "New Song Successfully Created!"
    return index(state)

@route
def cancel(state: State) -> Page:
    """
        This is a general purpose function for when a user aborts a process,
        such as creating a new song.

        Args:
            state (State): The state of the website and the values carried over from page to page.
        
        Returns:
            Page: The page that the user is sent to, which is the website's homepage.
    """
    state.status = None
    return index(state)

@route
def playlist_details(state: State, playlist_name: str) -> Page:
    """
        This function creates a page that lists all of the songs in a specified playlist. It
        also allows the user to both view the details of specific songs and manage the playlist.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            playlist_name (str): The name of the playlist that is being viewed. Used to retrive
            the data (songs) of that playlist.

        Returns:
            Page: The page that lists all of the songs in the given playlist.
    """
    state.status = None
    if state.current_playlist == None:
        location = find_playlist(state, playlist_name)
        state.current_playlist = state.playlists[location]
    songs = create_song_list(state.current_playlist)
    content = [
            Header(playlist_name),
            Div(songs),
            Button("Back", "return_to_overview")
        ]
    if not playlist_name == DEFAULT_PLAYLIST.name:
        # Ensures that the user will not be allowed to delete the default playlist.
        content.append(Button("Delete Playlist", "confirm_delete_playlist"))
    return Page(
        state,
        content
        )

@route
def song_details(state: State, song_name: str) -> Page:
    """
        This function creates a page that lists all of the details of a specific song. It
        also allows the user to both add the song to other playlists or remove it from a playlist.

        Args:
            state (State): The state of the website and the values carried over from page to page.
            song_name (str): The name of the song that is being viewed. Used to retrive
            the data of that song.

        Returns:
            Page: The page that lists all of the details of the given song.
    """
    state.status = None
    if state.current_song == None:
        location = find_song(state, song_name)
        state.current_song = state.current_playlist.songs[location]
    return Page(
        state,
        [
            Header(song_name),
            "Artists: " + state.current_song.artist + "\n",
            "Duration: " + seconds_to_time(state.current_song.duration) + "\n",
            "Genre: " + state.current_song.genre + "\n",
            Button("Add to Playlist", "select_playlist"),
            Button("Back", "return_to_playlist"),
            Button("Delete", "confirm_delete_song")
        ],
        )

@route
def return_to_overview(state: State) -> Page:
    """
        This function returns the user to the website's homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The website's homepage.
    """
    state.current_song = None
    state.current_playlist = None
    return index(state)

@route
def return_to_playlist(state: State) -> Page:
    """
        This function returns the user to the playlist details page.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The playlist details page.
    """
    state.current_song = None
    return playlist_details(state, state.current_playlist.name)

@route
def confirm_delete_playlist(state: State) -> Page:
    """
        This function prompts the user to confirm deletion of a given playlist.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The page asking the user if they'd like to delete the given playlist.
    """
    return Page(
        state,
        [
            Header('Are you sure you want to delete playlist "' + str(state.current_playlist.name) + '?"', 2),
            LineBreak(),
            Button("Delete", "delete_playlist"),
            Button("Cancel", "return_to_playlist")
        ]
        )

@route
def delete_playlist(state: State) -> Page:
    """
        This function deletes the given playlist, and returns the user to the website's homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The website's homepage.
    """
    state.playlists.remove(state.current_playlist)
    state.status = 'Playlist "' + str(state.current_playlist.name) + '" Successfully Deleted.'
    return return_to_overview(state)

@route
def confirm_delete_song(state: State) -> Page:
    """
        This function prompts the user to confirm deletion of a given song. The behavior
        of this function changes if the song is being deleted from the default playlist that
        contains all of the songs that have been added to the library.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The page asking the user if they'd like to delete the given song.
    """
    if state.current_playlist.name == DEFAULT_PLAYLIST.name:
        return Page(
        state,
        [
            Header('Are you sure you want to delete the song "' +
                   str(state.current_song.name) +
                   '" from your library?', 2),
            Header("Since you are deleting from the playlist of all added songs," +
                   " ALL instances of the song will be deleted.", 3),
            Button("Delete", "delete_song_instances"),
            Button("Cancel", "song_details", [Argument("song_name", state.current_song.name)])
        ]
        )
    else:
        return Page(
        state,
        [
            Header('Are you sure you want to remove song "'
                   + str(state.current_song.name) +
                   '" from this playlist?', 2),
            LineBreak(),
            Button("Remove", "delete_song"),
            Button("Cancel", "song_details", [Argument("song_name", state.current_song.name)])
        ]
        )

@route
def delete_song(state: State) -> Page:
    """
        This function deletes the given song, and returns the user to the website's homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The website's homepage.
    """
    state.current_playlist.songs.remove(state.current_song)
    state.status = 'Song "' + str(state.current_song.name) + '" Successfully Removed From Playlist "' + str(state.current_playlist.name) + '."'
    return return_to_overview(state)

@route
def delete_song_instances(state: State) -> Page:
    """
        This function deletes a given song from every playlist that contains the song, and then
        returns the user to the website's homepage.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The website's homepage.
    """
    for playlist in state.playlists:
        if song_in_playlist(playlist, state.current_song):
            playlist.songs.remove(state.current_song)
    state.status = 'Song "' + str(state.current_song.name) + '" Successfully Removed From Library.'
    return return_to_overview(state)

@route
def select_playlist(state: State) -> Page:
    """
        This function creates a list of playlists that do not have the given song.

        Args:
            state (State): The state of the website and the values carried over from page to page.

        Returns:
            Page: The list of all playlists that a given song can be added to.
    """
    available_playlists = show_available_playlists(state)
    return Page(
        state,
        [
            Header("Select Playlist"),
            Div(available_playlists),
            Button("Cancel", "song_details", [Argument("song_name", state.current_song.name)])
        ],
        )

@route
def add_song_to_playlist(state: State, playlist_name: str) -> Page:
    """
        This function adds a song to a selected playlist, and then returns the user
        to the website's homepage

        Args:
            state (State): The state of the website and the values carried over from page to page.
            playlist_name (str): The name of the playlist that the given song is being added to.
            Used to get the data (song list) of that specific playlist.
            
        Returns:
            Page: The website's homepage.
    """
    location = find_playlist(state, playlist_name)
    state.playlists[location].songs.append(state.current_song)
    state.status = "Song successfully added to playlist!"
    return index(state)

assert_equal(time_to_seconds("14:32:51"), 52371)
assert_equal(time_to_seconds("32:51"), 1971)
assert_equal(time_to_seconds(":32:51"), None)
assert_equal(time_to_seconds("1:51"), 111)
assert_equal(time_to_seconds("49"), 49)
assert_equal(time_to_seconds(":49"), None)
assert_equal(time_to_seconds("0:49"), 49)
assert_equal(time_to_seconds("00:00:49"), 49)
assert_equal(time_to_seconds("00:49"), 49)
assert_equal(time_to_seconds("Hi"), None)
assert_equal(time_to_seconds(""), None)
assert_equal(time_to_seconds("Hi:dd:en"), None)
assert_equal(time_to_seconds("30:30:30:30"), None)
assert_equal(time_to_seconds("100:00:00"), 360000)

assert_equal(check_format(["34", "17", "59"]), True)
assert_equal(check_format(["1043", "17", "59"]), True)
assert_equal(check_format(["34", "17", "59", "41"]), False)
assert_equal(check_format(["1043", "173", "59"]), False)
assert_equal(check_format(["173", "59"]), False)
assert_equal(check_format(["173a", "hi"]), False)

DEFAULT_PLAYLIST = Playlist("All Songs", [])
start_server(State(
    [DEFAULT_PLAYLIST],
    None,
    None,
    None
    ))
