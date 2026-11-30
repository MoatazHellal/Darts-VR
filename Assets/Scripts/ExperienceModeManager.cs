
using UnityEngine;

public class ExperienceModeManager : MonoBehaviour
{
    [Header("Assistance Modules")]
    [SerializeField] private FeedbackModule feedbackModule;
    [SerializeField] private DemoModule demoModule;

    public string CurrentMode { get; private set; } = "None";

    private void Awake()
    {
        DisableAllModes();
    }

    public bool ApplyMode(string mode)
    {
        if (mode != "Guidance" && mode != "Biofeedback")
        {
            Debug.LogError("Invalid experience mode: " + mode);
            return false;
        }

        if (feedbackModule == null)
        {
            Debug.LogError("FeedbackModule is not assigned!");
            return false;
        }

        if (demoModule == null)
        {
            Debug.LogError("DemoModule is not assigned!");
            return false;
        }

        bool isGuidance = mode == "Guidance";
        bool isBiofeedback = mode == "Biofeedback";

        DisableAllModes();

        SessionSettings.ExperienceMode = mode;
        CurrentMode = mode;

        feedbackModule.SetFeedbackEnabled(isBiofeedback);
        demoModule.SetFeedbackEnabled(isGuidance);

        Debug.Log("Applied experience mode: " + CurrentMode);
        Debug.Log("Feedback enabled: " + isBiofeedback);
        Debug.Log("Guidance enabled: " + isGuidance);

        return true;
    }

    public void DisableAllModes()
    {
        if (feedbackModule != null)
        {
            feedbackModule.SetFeedbackEnabled(false);
        }

        if (demoModule != null)
        {
            demoModule.SetFeedbackEnabled(false);
        }

        CurrentMode = "None";

        Debug.Log("All assistance modes disabled.");
    }
}
