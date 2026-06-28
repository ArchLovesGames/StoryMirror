export const mockFeedback = {
  overall_impression:
    'The story feels emotional and reflective, but the middle section slows down.',
  reader_profile: 'general_reader',
  confusing_sections: [
    {
      text: 'She looked at the door and remembered everything.',
      reason: 'The line is vague and does not explain what she remembered.',
      confidence: 0.78,
    },
  ],
  slow_sections: [
    {
      paragraph: 3,
      reason:
        'The description continues for too long without action or emotional change.',
      confidence: 0.72,
    },
  ],
  emotional_peaks: [
    {
      paragraph: 5,
      emotion: 'sadness',
      reason: 'The character finally admits what they lost.',
      confidence: 0.84,
    },
  ],
  repetitive_lines: [
    {
      text: 'She waited and waited.',
      reason: 'Similar waiting imagery appears multiple times.',
      confidence: 0.69,
    },
  ],
  strong_lines: [
    {
      text: 'The rain sounded like old memories returning.',
      reason: 'The image is vivid and emotionally clear.',
      confidence: 0.91,
    },
  ],
  suggested_fixes: [
    {
      original: 'She felt something, somehow, somewhere.',
      suggestion:
        'She felt a tightness in her chest, like the room had become smaller.',
      reason: 'The revised line is more specific and emotional.',
    },
  ],
  summary:
    'The story has a strong emotional core, but it needs clearer transitions and tighter pacing.',
  confidence_overall: 0.81,
}
