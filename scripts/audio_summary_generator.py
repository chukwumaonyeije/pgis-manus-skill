#!/usr/bin/env python3
"""
PGIS Audio Summary Generator
Generates podcast-style audio summaries using OpenAI TTS API.
Voice: nova (professional, chatty, authoritative female)
"""

import os
from pathlib import Path
from openai import OpenAI


class AudioSummaryGenerator:
    """Generate audio summaries of PGIS reports"""
    
    def __init__(self, voice: str = "nova", model: str = "tts-1-hd"):
        """
        Initialize audio generator.
        
        Args:
            voice: OpenAI TTS voice (nova, alloy, echo, fable, onyx, shimmer)
            model: TTS model (tts-1 or tts-1-hd for higher quality)
        """
        self.client = OpenAI()  # API key pre-configured in environment
        self.voice = voice
        self.model = model
    
    def generate_daily_readiness_script(
        self,
        status: str,
        metrics: dict,
        red_flags: list = None,
        yellow_flags: list = None,
        recommendations: list = None
    ) -> str:
        """
        Generate conversational script for daily readiness podcast.
        
        Args:
            status: GREEN, YELLOW, or RED
            metrics: Dictionary of current metrics
            red_flags: List of red flag reasons
            yellow_flags: List of yellow flag reasons
            recommendations: List of recommendations
        
        Returns:
            Conversational script text
        """
        red_flags = red_flags or []
        yellow_flags = yellow_flags or []
        recommendations = recommendations or []
        
        # Opening
        script = [
            "Good morning! This is your PGIS daily readiness briefing.",
            ""
        ]
        
        # Status announcement
        if status == "GREEN":
            script.append("Great news - you're showing a green light today! All systems are go for full training.")
        elif status == "YELLOW":
            script.append("We're looking at a yellow light this morning. Your body is asking for some modifications today.")
        else:  # RED
            script.append("I need you to pump the brakes today - we've got a red light. Your body is telling us it needs rest.")
        
        script.append("")
        
        # Key metrics summary
        script.append("Let's look at your numbers.")
        script.append(f"Your HRV is at {metrics.get('hrv', 'N/A')}, compared to your baseline.")
        script.append(f"Resting heart rate came in at {metrics.get('rhr', 'N/A')} beats per minute.")
        script.append(f"You got {metrics.get('sleep_hours', 'N/A')} hours of sleep last night.")
        script.append(f"Fasting glucose is {metrics.get('fasting_glucose', 'N/A')} milligrams per deciliter, with a {metrics.get('cgm_trend', 'stable')} trend.")
        script.append(f"Your Body Battery is at {metrics.get('body_battery', 'N/A')} out of 100.")
        script.append(f"And you're reporting a {metrics.get('doms', 'N/A')} out of 10 on the soreness scale.")
        script.append("")
        
        # Flags explanation
        if red_flags:
            script.append("Here's what's triggering the red light:")
            for flag in red_flags:
                # Make flags more conversational
                conversational_flag = flag.replace("→", "which means").replace("✗", "").strip()
                script.append(f"{conversational_flag}.")
            script.append("")
        
        if yellow_flags:
            script.append("Here's what's putting us in the yellow zone:")
            for flag in yellow_flags:
                conversational_flag = flag.replace("⚠", "").strip()
                script.append(f"{conversational_flag}.")
            script.append("")
        
        # Recommendations
        if status == "GREEN":
            script.append("So here's your game plan for today:")
            script.append("You're cleared for your full training session. Keep your heart rate in your prescribed aerobic zone with your training ceiling as the absolute limit.")
            script.append("If you're planning a fasted run, you're good to go, but make sure you're carrying glucose and checking your CGM every 10 to 15 minutes.")
            script.append("And as always, that minimum 10-minute warmup and 5-minute cooldown are non-negotiable.")
            
            if metrics.get('recent_strength'):
                script.append("One heads up - since you did strength work recently, keep an eye on your glucose tonight. You might want to have that bedtime snack ready, maybe 20 to 30 grams of complex carbs with some protein.")
        
        elif status == "YELLOW":
            script.append("Here's how we're going to modify your training today:")
            script.append("Drop your heart rate by 5 to 10 beats per minute below your usual aerobic zone.")
            script.append("Cut your planned workout duration by 25 to 50 percent. We're not skipping training, just dialing it back.")
            script.append("No fasted training today. Have 15 to 30 grams of carbohydrate before you head out.")
            script.append("Skip any strength work - keep it aerobic only.")
            script.append("Extend that warmup to at least 15 minutes, and check your CGM every 15 minutes during the workout.")
            script.append("Carry double your normal glucose supply, and make sure you check your blood sugar immediately after you finish, then do a nice long cooldown of at least 10 minutes.")
        
        else:  # RED
            script.append("Today is a recovery day, plain and simple. No structured training, no strength work.")
            script.append("If you want to move a little, keep it to very light walking - under 2 miles per hour.")
            script.append("Focus on the recovery fundamentals: prioritize sleep, dial in your nutrition, and manage stress.")
            script.append("Keep monitoring your glucose throughout the day, and let's figure out what's driving these numbers.")
            script.append("Aim for 8-plus hours of sleep tonight if you can.")
            script.append("If these markers don't start improving within 48 hours, let's consider checking in with your medical team.")
        
        script.append("")
        
        # Closing
        if status == "GREEN":
            script.append("Bottom line: you're ready to train smart today. Have a great workout, and I'll check in with you tomorrow!")
        elif status == "YELLOW":
            script.append("Remember, yellow doesn't mean stop - it means adjust. Listen to your body, make these modifications, and you'll be back in the green soon.")
        else:
            script.append("I know rest days can be frustrating, but this is how we stay healthy for the long game. Your body will thank you tomorrow.")
        
        return " ".join(script)
    
    def generate_post_workout_script(
        self,
        workout_type: str,
        duration: str,
        volume: str,
        glucose_response: str,
        body_battery_change: int,
        optimization_notes: list = None
    ) -> str:
        """
        Generate conversational script for post-workout analysis podcast.
        
        Args:
            workout_type: "strength", "aerobic", "mixed"
            duration: Workout duration string
            volume: Volume description
            glucose_response: "optimal", "suboptimal", "poor"
            body_battery_change: Change in body battery
            optimization_notes: List of optimization recommendations
        
        Returns:
            Conversational script text
        """
        optimization_notes = optimization_notes or []
        
        script = [
            "Hey there, let's break down your workout from today.",
            ""
        ]
        
        # Workout summary
        script.append(f"You completed a {workout_type} session lasting {duration}, moving {volume}.")
        script.append("")
        
        # Metabolic response
        if glucose_response == "optimal":
            script.append("Your metabolic response was excellent. Glucose stayed stable throughout the session, and you're showing strong insulin sensitivity.")
            script.append(f"Your Body Battery shifted by {body_battery_change} points, which confirms you're in a good adaptation phase.")
        elif glucose_response == "suboptimal":
            script.append("Your glucose response was okay, but not optimal. We saw some dips during the workout, though nothing dangerous.")
            script.append(f"Body Battery changed by {body_battery_change} points, which suggests the session was a bit more taxing than ideal.")
        else:  # poor
            script.append("I'm seeing some red flags in your metabolic response. Glucose dropped more than we'd like during the session.")
            script.append(f"Your Body Battery took a hit of {body_battery_change} points, which tells us this was too much stress for your current state.")
        
        script.append("")
        
        # Optimization recommendations
        if optimization_notes:
            script.append("Here's what I'm recommending for optimization:")
            for note in optimization_notes:
                script.append(f"{note}.")
            script.append("")
        
        # Closing
        if glucose_response == "optimal":
            script.append("Overall, this was a solid session. Keep doing what you're doing, and we'll keep building on this foundation.")
        elif glucose_response == "suboptimal":
            script.append("Not a bad session, but let's make those adjustments for next time. Small tweaks will get us back to optimal.")
        else:
            script.append("Let's take these lessons and adjust your approach. Remember, we're optimizing for the long game here.")
        
        return " ".join(script)
    
    def generate_audio(self, script: str, output_path: str) -> str:
        """
        Generate audio file from script using OpenAI TTS.
        
        Args:
            script: Text script to convert to speech
            output_path: Path where audio file should be saved
        
        Returns:
            Path to generated audio file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        response = self.client.audio.speech.create(
            model=self.model,
            voice=self.voice,
            input=script
        )
        
        response.stream_to_file(str(output_path))
        
        return str(output_path)
    
    def generate_daily_readiness_audio(
        self,
        status: str,
        metrics: dict,
        output_path: str,
        red_flags: list = None,
        yellow_flags: list = None,
        recommendations: list = None
    ) -> str:
        """
        Generate complete daily readiness audio summary.
        
        Args:
            status: GREEN, YELLOW, or RED
            metrics: Dictionary of current metrics
            output_path: Path where audio file should be saved
            red_flags: List of red flag reasons
            yellow_flags: List of yellow flag reasons
            recommendations: List of recommendations
        
        Returns:
            Path to generated audio file
        """
        script = self.generate_daily_readiness_script(
            status, metrics, red_flags, yellow_flags, recommendations
        )
        return self.generate_audio(script, output_path)
    
    def generate_post_workout_audio(
        self,
        workout_type: str,
        duration: str,
        volume: str,
        glucose_response: str,
        body_battery_change: int,
        output_path: str,
        optimization_notes: list = None
    ) -> str:
        """
        Generate complete post-workout analysis audio.
        
        Args:
            workout_type: "strength", "aerobic", "mixed"
            duration: Workout duration string
            volume: Volume description
            glucose_response: "optimal", "suboptimal", "poor"
            body_battery_change: Change in body battery
            output_path: Path where audio file should be saved
            optimization_notes: List of optimization recommendations
        
        Returns:
            Path to generated audio file
        """
        script = self.generate_post_workout_script(
            workout_type, duration, volume, glucose_response,
            body_battery_change, optimization_notes
        )
        return self.generate_audio(script, output_path)


# Example usage
if __name__ == "__main__":
    generator = AudioSummaryGenerator()
    
    # Example daily readiness audio
    example_metrics = {
        'hrv': 29.0,
        'rhr': 59,
        'sleep_hours': 7.5,
        'fasting_glucose': 93,
        'cgm_trend': 'stable',
        'body_battery': 77,
        'doms': 2,
        'recent_strength': False
    }
    
    script = generator.generate_daily_readiness_script(
        status="GREEN",
        metrics=example_metrics
    )
    
    print("Generated Script:")
    print("=" * 70)
    print(script)
    print("=" * 70)
    print("\nTo generate audio, call: generator.generate_audio(script, 'output.mp3')")
