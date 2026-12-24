# Stratégie de branchement et gouvernance

- `main` contient la version intégrée et validée.
- Chaque fonctionnalité est développée sur une branche `feature/...`.
- Les changements sont proposés par Pull Request vers `main`.
- Un autre membre relit la Pull Request avant la fusion.
- Les tests unitaires doivent réussir avant la fusion.
- Les commits suivent Conventional Commits, par exemple :
  `feat(student): add student search`.
- La version validée est identifiée par le tag `v1.1.0`.