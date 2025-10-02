import  streamlit as st
import random
from Application import city_weather_information,news_details,get_news_details,smart_planner

st.set_page_config(page_title="Your Morning Buddy",layout="wide")

st.markdown("""
<style>
.block-container {padding: 2rem 1rem;}      
</style>
""", unsafe_allow_html=True)



def get_random_quote():
    quotes = [
        "Good morning! Remember, every line of code you write today brings your project one step closer to becoming something impactful.",
        "Don’t worry if your project looks messy right now — every masterpiece begins as a rough sketch, and refinement makes it shine.",
        "The bugs you fix today are not failures, they are stepping stones that teach you how to build stronger applications tomorrow.",
        "Consistency beats speed — one commit every day builds a project that can change your future more than bursts of effort once in a while.",
        "Every time you sit down to code in the morning, you’re not just solving problems, you’re training your mind to think sharper and grow stronger.",
        "A project doesn’t need to be perfect to matter — it just needs to grow a little each day, just like you do.",
        "Every feature you add may seem small, but together they build something powerful — trust the process and keep going.",
        "Morning energy is fuel for your creativity — use it to design, build, and refine the dreams you want to turn into reality.",
        "Your app may just look like lines of code now, but remember — every successful product started as a simple idea written by someone like you.",
        "Debugging can feel frustrating, but every error message is actually a hidden teacher guiding you toward a better solution."
    ]
    return random.choice(quotes)

def get_random_image():
    image_urls=[
        "https://media.istockphoto.com/id/1161561165/photo/silhouette-of-the-meditaion-man-on-the-mountain.webp?a=1&b=1&s=612x612&w=0&k=20&c=x1b5DOkmCCuDomAQTnYC1aJDx6td2KwFlHNr22kjRPE=",
        "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8bW9ybmluZ3xlbnwwfHwwfHx8MA%3D%3D",
        "https://images.unsplash.com/photo-1552650272-b8a34e21bc4b?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Nnx8bW9ybmluZ3xlbnwwfHwwfHx8MA%3D%3D",
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTF8fG1vcm5pbmd8ZW58MHx8MHx8fDA%3D",
        "https://media.istockphoto.com/id/514717606/photo/woman-in-yoga-vrikshasana-tree-pose-outdoors.webp?a=1&b=1&s=612x612&w=0&k=20&c=H1YoRuGzqZ_s7xnhk-Fc_QynixuLlCtJr0g3hqbj1Ys="
    ]
    return random.choice(image_urls)

# Sidebar
with st.sidebar:
    st.title("Navigation")
    st.markdown("---")
    st.markdown("<h2>Choose a Page</h2>", unsafe_allow_html=True)
    navigation=st.radio("",["Home","Get Weather of Your City","News By Interest","Smart Planner"])
    st.markdown("---")

# Home Page
def get_home():
    # Main Title
    st.markdown("<h1 style='text-align:center; font-size:40px; color:#ff9800;'>☀️ Your Morning Buddy</h1>", unsafe_allow_html=True)
    st.markdown("<hr style='border:1px solid #ddd'>", unsafe_allow_html=True)

    # Thought of the Day
    st.markdown("<h2 style='text-align:center; color:#4CAF50;'>🌿 Thought of Your Day</h2>", unsafe_allow_html=True)

    # Centered success message
    st.markdown("""
        <style>
        .stAlert p { text-align: center; font-size:18px; font-style: italic; }
        </style>
    """, unsafe_allow_html=True)
    st.success(f"✨ {get_random_quote()} ✨")

    # Flexbox Styles
    st.markdown("""
       <style>
       .flex-container {
           display: flex;
           align-items: center; 
           justify-content: center;
           gap: 40px;
           margin-top: 30px;
           margin-bottom: 30px;
       }
       .flex-item {
           flex: 1;
           text-align: center;
       }
       img {
           max-width: 80%;
           height: auto;
           border-radius: 15px;
           box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
       }
       .routine-box {
           background: #f9f9f9;
           padding: 20px;
           border-radius: 12px;
           box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
           text-align: left;
       }
       .routine-box h3 {
           color: #2196F3;
           margin-bottom: 15px;
           text-align:center;
       }
       .routine-box p {
           font-size: 16px;
           margin: 6px 0;
       }
       @media (max-width: 768px) {
           .hide-on-mobile {
               display: none !important;
           }
           img {
               max-width: 100%;
           }
       }
       </style>
    """, unsafe_allow_html=True)

    # Image + Morning Routine
    st.markdown(f"""
       <div class="flex-container">
           <div class="flex-item">
               <img src="{get_random_image()}" alt="Random Image">
           </div>
           <div class="flex-item hide-on-mobile routine-box">
               <h3>🌅 Morning Routine</h3>
               <p>💧 Start your day with a glass of water</p>
               <p>🤸‍♂️ Stretch for 5 minutes to wake up your body</p>
               <p>🥗 Eat a nutritious breakfast</p>
               <p>🧘‍♀️ Take a moment to meditate</p>
               <p>✅ Set one achievable goal for today</p>
           </div>
       </div>
    """, unsafe_allow_html=True)

    # Footer Note
    st.markdown("<hr style='border:1px solid #ddd'>", unsafe_allow_html=True)
    st.markdown("<h6 style='text-align:center; color:gray;'>📌 Use Sidebar to Explore More Features</h6>", unsafe_allow_html=True)

# Weather Page
def get_your_city_weather():
    st.title("🌧️ Get Weather of Your City")
    city=st.text_input("Enter Your City Name",placeholder="Mumbai")
    weather_btn=st.button("Fetch Information")
    if weather_btn:
        if not city:
            st.error("! Enter Your City Name")
        else:
            with st.spinner("Wait for your city weather ..."):
                weather_info = city_weather_information(city)
                if weather_info:
                    st.subheader(f"Weather Information of {city}")
                    st.success(f"{weather_info}")

# News Page
def get_news_by_interest():
    st.title("📰 Get News By Interest")
    interest=st.text_input("Enter Your Interest Name",placeholder="Cricket")
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
     news_btn=st.button("Get News By Interest")
    with col2:
        stop_btn=st.button("Stop Generating News")
    if news_btn:
        with st.spinner("Wait we are checking available news according to your interest ..."):
            news_list=get_news_details(interest)
        if news_list:
            url = []
            title = []
            image_url = []
            for news in news_list:
                url.append(news["url"])
                title.append(news["title"])
                image_url.append(news["urlToImage"])

            for i in range(len(url)):
                if not stop_btn:
                    with st.spinner("Fetching News Details ..."):
                        news_summary = news_details(url[i])
                        st.title(f"{title[i]}")
                        st.markdown(f"<h5>Article URL :-  <a href={url[i]} >{url[i]} </a> </h5>  ", unsafe_allow_html=True)
                        if image_url[i]:
                            st.image(image_url[i])
                        else:
                            st.warning("Image Not Found")
                        st.markdown(f"<h4 style='font-weight=bold'>{news_summary}</h4>",unsafe_allow_html=True)
                else:
                    break

        else:
            st.error("! No News Found")

# Smart Planner Page
def get_planner():
    st.title("📅 Your Smart Planner")
    city_name=st.text_input("Enter Your City Name",placeholder="Mumbai")
    smart_btn=st.button("Let's Plan")
    if smart_btn:
        if not city_name:
            st.error("! Enter Your City Name")
        else:
            with st.spinner("Wait for your smart planner ..."):
                city_info=smart_planner(city_name)
                st.write(city_info)
                st.success("Have a nice day")


#Routing
if navigation=="Home":
    get_home()
elif navigation=="Get Weather of Your City":
    get_your_city_weather()
elif navigation=="News By Interest":
    get_news_by_interest()
elif navigation=="Smart Planner":
    get_planner()





