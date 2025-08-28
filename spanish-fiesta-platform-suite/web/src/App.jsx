import React, { useState } from "react";
import MascotClassroom from "./components/MascotClassroom";
import HangmanGameScene from "./components/HangmanGameScene";
import ConfettiCelebration from "./components/ConfettiCelebration";
import MascotAvatarCustomizer from "./components/MascotAvatarCustomizer";
import MascotLipSyncPlayer from "./components/MascotLipSyncPlayer";
import Leaderboard from "./components/Leaderboard";
import SocialShare from "./components/SocialShare";
import PremiumModal from "./components/PremiumModal";
import SEO from "./components/SEO";
import BlogFeed from "./components/BlogFeed";
import ARMascot from "./components/ARMascot";
import DailyChallenge from "./components/DailyChallenge";
import MemeReview from "./components/MemeReview";
import MascotQnA from "./components/MascotQnA";
import StoryMode from "./components/StoryMode";
import AchievementPanel from "./components/AchievementPanel";
import AccessibilitySettings from "./components/AccessibilitySettings";
import EventBanner from "./components/EventBanner";
import NotificationSettings from "./components/NotificationSettings";
import LanguageToggle from "./components/LanguageToggle";
import CustomFlashcardMaker from "./components/CustomFlashcardMaker";
import LessonPlanner from "./components/LessonPlanner";
import { BrowserRouter as Router, Route, Switch } from "react-router-dom";

function App() {
  const [premium, setPremium] = useState(false);
  return (
    <Router>
      <SEO title="Spanish Fiesta: Epic Language Suite" />
      <EventBanner />
      <AccessibilitySettings />
      <LanguageToggle />
      <NotificationSettings />
      <div className="app-container">
        <MascotAvatarCustomizer />
        <nav>
          <a href="/">Home</a>
          <a href="/games">Games</a>
          <a href="/leaderboard">Leaderboard</a>
          <a href="/premium">Premium</a>
          <a href="/blog">Blog</a>
        </nav>
        <Switch>
          <Route path="/" exact>
            <MascotClassroom
              audioSrc="/assets/audio/mascot_welcome_en.mp3"
              text="¡Bienvenidos a la Spanish Fiesta!"
            />
            <DailyChallenge />
            <StoryMode />
            <MemeReview />
          </Route>
          <Route path="/games">
            <HangmanGameScene
              word="Fiesta"
              audioSrc="/assets/audio/game_tutorial_hangman.mp3"
            />
            <CustomFlashcardMaker />
            <LessonPlanner />
          </Route>
          <Route path="/leaderboard">
            <Leaderboard />
            <AchievementPanel />
          </Route>
          <Route path="/premium">
            <PremiumModal onUpgrade={() => setPremium(true)} />
          </Route>
          <Route path="/blog">
            <BlogFeed />
          </Route>
        </Switch>
        <MascotLipSyncPlayer
          audioSrc="/assets/audio/mascot_hola_es.mp3"
          text="¡Aprende español jugando!"
        />
        <ARMascot />
        <MascotQnA />
        <SocialShare />
        {premium && <ConfettiCelebration />}
      </div>
    </Router>
  );
}

export default App;