
using UnityEngine;

public class DartboardSurface : MonoBehaviour
{
    [SerializeField] private Transform boardCenter;

    private int[] sectorScores =
    {
        20, 1, 18, 4, 13, 6, 10, 15, 2, 17,
        3, 19, 7, 16, 8, 11, 14, 9, 12, 5
    };

    [SerializeField] private float innerBullRadius = 0.00635f;
    [SerializeField] private float outerBullRadius = 0.0159f;
    [SerializeField] private float tripleInnerRadius = 0.099f;
    [SerializeField] private float tripleOuterRadius = 0.107f;
    [SerializeField] private float doubleInnerRadius = 0.162f;
    [SerializeField] private float doubleOuterRadius = 0.170f;

    [SerializeField] private FeedbackModule feedbackModule;

    public void RegisterHit(
        Vector3 impactPosition,
        ThrowData throwData)
    {
        if (boardCenter == null)
            return;

        Vector3 offset =
            impactPosition - boardCenter.position;

        float x = -Vector3.Dot(
            offset,
            boardCenter.right
        );

        float y = Vector3.Dot(
            offset,
            boardCenter.up
        );

        // Physical distance from the board center
        float distance =
            new Vector2(x, y).magnitude;

        // Account for the dartboard scale
        float scale =
            Mathf.Abs(boardCenter.lossyScale.x);

        float angle =
            Mathf.Atan2(x, y) * Mathf.Rad2Deg;

        angle = Mathf.Repeat(angle + 9f, 360f);

        int sectorIndex =
            Mathf.FloorToInt(angle / 18f);

        int sectorScore = sectorScores[sectorIndex];

        int score;
        string zone;

        // Score calculation with scaled radii
        if (distance > doubleOuterRadius * scale)
        {
            score = 0;
            zone = "Outside";
        }
        else if (distance <= innerBullRadius * scale)
        {
            score = 50;
            zone = "Bullseye";
        }
        else if (distance <= outerBullRadius * scale)
        {
            score = 25;
            zone = "Outer Bull";
        }
        else if (distance >= doubleInnerRadius * scale)
        {
            score = sectorScore * 2;
            zone = $"Double {sectorScore}";
        }
        else if (distance >= tripleInnerRadius * scale &&
                 distance <= tripleOuterRadius * scale)
        {
            score = sectorScore * 3;
            zone = $"Triple {sectorScore}";
        }
        else
        {
            score = sectorScore;
            zone = $"Single {sectorScore}";
        }

        // ==========================================
        // ORIGINAL FEEDBACK MECHANISM
        // ==========================================

        if (feedbackModule != null)
        {
            feedbackModule.OnImpact(
                throwData,
                score,
                zone,
                distance
            );
        }

        // ==========================================
        // EXPERIMENT INTEGRATION
        // Record impact independently of feedback
        // ==========================================

        if (TrialRecorder.Instance != null)
        {
            TrialRecorder.Instance.OnDartImpact(
                throwData,
                impactPosition,
                score,
                zone,
                distance
            );
        }
    }
}
