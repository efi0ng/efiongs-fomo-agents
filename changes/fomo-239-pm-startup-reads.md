PATCH
The PM skill's start-up reads the sessions and their `pm` labels from the check (`fomo pm-check`) instead of reading them again with `hc ls` and `hc get`.
