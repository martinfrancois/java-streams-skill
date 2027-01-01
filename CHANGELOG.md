# Changelog

## [1.2.9](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.8...v1.2.9) (2027-01-01)


### Bug Fixes

* **eval:** preserve tessl exit status in run_eval_suite.sh main ([5311878](https://github.com/martinfrancois/java-streams-skill/commit/53118784832e936b1c12af04f63bf9745968e489))
* **scripts:** keep the evals backup when restoring it fails ([8e8270d](https://github.com/martinfrancois/java-streams-skill/commit/8e8270db432b7d1b86a8931209f5cbf95a63d01e))
* **scripts:** resolve symlinks before checking a scenario's suite ([986a885](https://github.com/martinfrancois/java-streams-skill/commit/986a885516b08b47a189a3446c5886dda6d489b6))
* **scripts:** restrict scenario selection to the requested suite ([78a8fb4](https://github.com/martinfrancois/java-streams-skill/commit/78a8fb495361513ecf37c675b4c31dc5dc9ee206))

## [1.2.8](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.7...v1.2.8) (2026-11-09)


### Bug Fixes

* **skill:** keep unrequested rewrite narration out of the file ([ae02c0a](https://github.com/martinfrancois/java-streams-skill/commit/ae02c0a34c526408ecb411282d5cc3dcbdf41b6b))

## [1.2.7](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.6...v1.2.7) (2026-11-02)


### Bug Fixes

* **evals:** ask 44's prompt for the comment its checklist scores ([216fc5c](https://github.com/martinfrancois/java-streams-skill/commit/216fc5cead0b7074c96655950ef6f6c726f64aee))

## [1.2.6](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.5...v1.2.6) (2026-10-21)


### Bug Fixes

* **evals:** state 35's limit in its prompt and accept a derived key in 34 ([d4f65ac](https://github.com/martinfrancois/java-streams-skill/commit/d4f65acd56c042d34e04dc0dc708d19797a57b56))
* **skill:** read the prompt's limit before extracting any helper ([3047909](https://github.com/martinfrancois/java-streams-skill/commit/30479090f26fb1572cf90403c12dca790e91bba1))

## [1.2.5](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.4...v1.2.5) (2026-10-21)


### Bug Fixes

* **evals:** publish the three-scenario main suite ([81fb1e0](https://github.com/martinfrancois/java-streams-skill/commit/81fb1e04d6f4838fb51553a5d68bf8075e86c0d7))

## [1.2.4](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.3...v1.2.4) (2026-10-21)


### Bug Fixes

* **evals:** correct the local-screen summary and 57's explanation item ([5c48cb2](https://github.com/martinfrancois/java-streams-skill/commit/5c48cb22eda5ef06eeed4a10c2f1884720b17ab7))
* **evals:** rename the 57 record and clear stale metadata ([59e0d66](https://github.com/martinfrancois/java-streams-skill/commit/59e0d664bb2ec524b3649bdbff4e6f7cc33c7cef))
* **evals:** say what the hosted runs overturned and note 57's prompt change ([8a5e1b0](https://github.com/martinfrancois/java-streams-skill/commit/8a5e1b0f0486bd8d559d9c9aa38859fe2d2e9c3d))
* **scripts:** run the local solver in restricted mode ([a1b7740](https://github.com/martinfrancois/java-streams-skill/commit/a1b7740f257a629acf4f2204c7101436f24ca284))
* **skill:** answer what the prompt asks for and keep limited changes limited ([bf15f7d](https://github.com/martinfrancois/java-streams-skill/commit/bf15f7d70b093a856b5a575b6e00470ffd954a27))
* **skill:** drop the last checklist echoes and the banned words ([3341ced](https://github.com/martinfrancois/java-streams-skill/commit/3341ced9cba22f772faa32f62fa3b80289cd9a5e))
* **skill:** keep the version gates in the API reference only ([66ceb48](https://github.com/martinfrancois/java-streams-skill/commit/66ceb481c6e49e1bbe3dd84e465b4590ea0da7d5))
* **skill:** name the Stream API operations in the trigger clause ([ea9aa03](https://github.com/martinfrancois/java-streams-skill/commit/ea9aa034a911cd6099d1739a3a5610cd28a51e33))
* **skill:** put requested explanations in the file and stop at the prompt's limits ([69566aa](https://github.com/martinfrancois/java-streams-skill/commit/69566aab3789d462bb8af3295583c44a3b18bc7b))
* **skill:** say the rules in general words ([8d7f778](https://github.com/martinfrancois/java-streams-skill/commit/8d7f7783f8bb244818b14295e046d22d52155328))
* **skill:** shorten the two sentences the CI review judge names ([f1178a3](https://github.com/martinfrancois/java-streams-skill/commit/f1178a3704240b845ce837f8018245d8b54d4147))
* **skill:** split the explanation rule into two short bullets ([44e01a5](https://github.com/martinfrancois/java-streams-skill/commit/44e01a5668f705d885a941da7062bea3c2fae731))
* **skill:** state each delivery rule once ([3f1dafe](https://github.com/martinfrancois/java-streams-skill/commit/3f1dafec3b4ef3ea7ea3f3e963446dfc935b5a84))
* **skill:** word the explanation and existence-loop rules without criteria echoes ([ac37eb0](https://github.com/martinfrancois/java-streams-skill/commit/ac37eb06a92f1f0f6316a491c2c47c59229eb614))

## [1.2.3](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.2...v1.2.3) (2026-10-20)


### Bug Fixes

* **skill:** add the lookup, mutability, splitting, layout, and write-boundary rules ([be4d3ec](https://github.com/martinfrancois/java-streams-skill/commit/be4d3ece1336097991a6395a9ce58cc1a48ada09))
* **skill:** keep the new rules inside the skill's own scope ([e0d531f](https://github.com/martinfrancois/java-streams-skill/commit/e0d531f2748e7238035ffb9ebbbee38e47eceb9e))
* **skill:** say the new rules in the skill's words, not the checklists' ([cea8c63](https://github.com/martinfrancois/java-streams-skill/commit/cea8c630d53c83b32ef43486cc74c378b68cf28f))

## [1.2.2](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.1...v1.2.2) (2026-10-04)


### Bug Fixes

* **skill:** tighten the stream workflow for the current Tessl reviewer ([#94](https://github.com/martinfrancois/java-streams-skill/issues/94)) ([eaea5a1](https://github.com/martinfrancois/java-streams-skill/commit/eaea5a183e669864ed0f5a66b54c58a1c2a31a08))

## [1.2.1](https://github.com/martinfrancois/java-streams-skill/compare/v1.2.0...v1.2.1) (2026-09-21)


### Bug Fixes

* **renovate:** separate majors and automerge non-major updates ([a9be000](https://github.com/martinfrancois/java-streams-skill/commit/a9be00021fd703676e122f51a9568612bb44c75d))

## [1.2.0](https://github.com/martinfrancois/java-streams-skill/compare/v1.1.4...v1.2.0) (2026-06-28)


### Features

* **readiness:** add budget-aware eval gate ([5241e24](https://github.com/martinfrancois/java-streams-skill/commit/5241e242f995efc186ac04a86c9637e4eff5dddc))


### Bug Fixes

* **evals:** align hosted eval runner ([6636310](https://github.com/martinfrancois/java-streams-skill/commit/663631025d35b8c04582027aede057f89509fcfa))
* **skill:** tighten stream guidance ([98eeb2c](https://github.com/martinfrancois/java-streams-skill/commit/98eeb2c0478a971c22103a5062a83e4c66c9f9cb))

## [1.1.4](https://github.com/martinfrancois/java-streams-skill/compare/v1.1.3...v1.1.4) (2026-06-08)


### Bug Fixes

* **skill:** improve hard-stop audit guidance ([efc35bb](https://github.com/martinfrancois/java-streams-skill/commit/efc35bb326764756a46166eadfda449020949669))

## [1.1.3](https://github.com/martinfrancois/java-streams-skill/compare/v1.1.2...v1.1.3) (2026-06-08)


### Bug Fixes

* **skill:** preserve requested Java artifact structure ([03600ea](https://github.com/martinfrancois/java-streams-skill/commit/03600ea00af4a12a059b1f35fe6ed2c4679bc0f0))

## [1.1.2](https://github.com/martinfrancois/java-streams-skill/compare/v1.1.1...v1.1.2) (2026-06-08)


### Bug Fixes

* **evals:** rebalance main eval uplift ([#25](https://github.com/martinfrancois/java-streams-skill/issues/25)) ([135397e](https://github.com/martinfrancois/java-streams-skill/commit/135397e77ce0e17bb471f50cc67aa559ec0e2f2d))

## [1.1.1](https://github.com/martinfrancois/java-streams-skill/compare/v1.1.0...v1.1.1) (2026-06-07)


### Bug Fixes

* **skill:** clarify uppercase performance guidance ([#22](https://github.com/martinfrancois/java-streams-skill/issues/22)) ([d8db2e7](https://github.com/martinfrancois/java-streams-skill/commit/d8db2e7ff295aac4a745357c15434a2d659d1d7a))

## [1.1.0](https://github.com/martinfrancois/java-streams-skill/compare/v1.0.0...v1.1.0) (2026-06-07)


### Features

* **skill:** add stream lambda purity guidance ([302139b](https://github.com/martinfrancois/java-streams-skill/commit/302139b55e6cc70138513751f7110b93e48eff0a))


### Bug Fixes

* **evals:** clarify review focus scoring ([129c43f](https://github.com/martinfrancois/java-streams-skill/commit/129c43fa0e775fb0871cbf1df4d96876ae62c706))

## [1.0.0](https://github.com/martinfrancois/java-streams-skill/compare/v0.1.4...v1.0.0) (2026-06-07)


### Bug Fixes

* **release:** publish 1.0.0 ([5e527f0](https://github.com/martinfrancois/java-streams-skill/commit/5e527f039c7ac12832f89eb8ec3236c91eced760))

## [0.1.4](https://github.com/martinfrancois/java-streams-skill/compare/v0.1.3...v0.1.4) (2026-06-07)


### Bug Fixes

* **evals:** publish updated main eval suite ([8e34491](https://github.com/martinfrancois/java-streams-skill/commit/8e3449165aff8296c09802711d73a13e5b8fe3f1))

## [0.1.3](https://github.com/martinfrancois/java-streams-skill/compare/v0.1.2...v0.1.3) (2026-06-07)


### Bug Fixes

* **skill:** add inline actionability example ([46e4e0c](https://github.com/martinfrancois/java-streams-skill/commit/46e4e0c4b3c69bb10d7dfc2c12b1c829018d75c8))

## [0.1.2](https://github.com/martinfrancois/java-streams-skill/compare/v0.1.1...v0.1.2) (2026-06-07)


### Bug Fixes

* accept clear availability carriers in the offer availability eval ([d4be973](https://github.com/martinfrancois/java-streams-skill/commit/d4be9734d7de5b93f54306ba9b93fb5f6386ba5b))
* optimize Java streams skill review guidance ([eb69f58](https://github.com/martinfrancois/java-streams-skill/commit/eb69f58ee544cf1a4aaa462e3601901bdae18b61))


### Documentation

* simplify eval explanation in the README ([f3153c9](https://github.com/martinfrancois/java-streams-skill/commit/f3153c9b010dfdd8de1e2f9a1d9d2e56d8186481))

## [0.1.1](https://github.com/martinfrancois/java-streams-skill/compare/v0.1.0...v0.1.1) (2026-06-07)


### Features

* add versioned stream scan header ([527fe1e](https://github.com/martinfrancois/java-streams-skill/commit/527fe1e8fd603a70e4092d0ecc15edd926562abd))
* create java streams skill ([9a450de](https://github.com/martinfrancois/java-streams-skill/commit/9a450de55dec278d909cc49522434eed51664ad2))


### Bug Fixes

* address repository review findings ([f0b01a8](https://github.com/martinfrancois/java-streams-skill/commit/f0b01a8cf6078eeae5ff2264b520cbc6af4df945))
* address stream review findings ([623352d](https://github.com/martinfrancois/java-streams-skill/commit/623352dda7563eb1d5b81c8a810609aa4e7f0fff))
* align find-first and subtype stream guidance ([9e5834d](https://github.com/martinfrancois/java-streams-skill/commit/9e5834d9b4240021ef76e7b14d0a7c5efd133b25))
* align gatherer guidance with Java 24 ([3d5191a](https://github.com/martinfrancois/java-streams-skill/commit/3d5191a1f65461695a03c7f49f13cf29ab12c8c0))
* align stream skill purpose and carrier guidance ([6169857](https://github.com/martinfrancois/java-streams-skill/commit/6169857dae6b80509071ecf1eaaac68c7d456524))
* avoid null sentinels in concurrent stream examples ([77ad27b](https://github.com/martinfrancois/java-streams-skill/commit/77ad27bf585fd3c5e49095f46e73782f98bcbeb7))
* call out filtered first-element semantics ([dfe0371](https://github.com/martinfrancois/java-streams-skill/commit/dfe0371ac6d05f69daaed1b1493635c8e12151c5))
* check imports for stream rewrites ([568f488](https://github.com/martinfrancois/java-streams-skill/commit/568f488f8750b0c89964e98950c76b5ab3b6186e))
* clarify count scan precision ([eeedd10](https://github.com/martinfrancois/java-streams-skill/commit/eeedd1077e1ade524cc673aa7659313b5ddc1229))
* clarify drift and priority audit wording ([3bf12db](https://github.com/martinfrancois/java-streams-skill/commit/3bf12db027b300ef062625c1be0fa6c58ce85037))
* close repo-wide review gaps ([105b638](https://github.com/martinfrancois/java-streams-skill/commit/105b6383399cd63b8ee6146def3996cb4858413f))
* close stream eval review gaps ([8d89c71](https://github.com/martinfrancois/java-streams-skill/commit/8d89c719f0208a72d2243ea404df87b858cc1e1a))
* document Java gatherer preview requirements ([b69a65f](https://github.com/martinfrancois/java-streams-skill/commit/b69a65f9347f723b59a9fb99fac4e775649a7745))
* harden release validation workflow ([9e89510](https://github.com/martinfrancois/java-streams-skill/commit/9e89510a2718972f2db11a0b9804b1590cc0244a))
* harden stream scan command ([b57fc36](https://github.com/martinfrancois/java-streams-skill/commit/b57fc36d7eea2349afa979f67873c522bbf16f7f))
* keep scan details out of short reviews ([44340c2](https://github.com/martinfrancois/java-streams-skill/commit/44340c2b3b2e0e561648aa096d8c4afb319b017d))
* keep stream reviews concise ([31a528d](https://github.com/martinfrancois/java-streams-skill/commit/31a528da855c35d43c119592e85bd2be42c2358f))
* keep stream skill workflow concise ([8a0fa0b](https://github.com/martinfrancois/java-streams-skill/commit/8a0fa0b219ddc9b3332d2334d79db65c795af2bd))
* keep version drift audits scoped ([e53d8b4](https://github.com/martinfrancois/java-streams-skill/commit/e53d8b4f048b1e00ee9bd34c40f438090a555c97))
* prefer mapMulti for subtype emission ([c8918eb](https://github.com/martinfrancois/java-streams-skill/commit/c8918eba5bc9d940233762867db4aeef91b30c79))
* preserve first-element stream behavior ([7612116](https://github.com/martinfrancois/java-streams-skill/commit/7612116f50599e396de15d3de209b3046c2b2864))
* rebalance stream scan evals ([18dd2bb](https://github.com/martinfrancois/java-streams-skill/commit/18dd2bbf52be4f0a13027202504f9a24bbc70099))
* reinforce teeing and reduce classification guidance ([5dd3132](https://github.com/martinfrancois/java-streams-skill/commit/5dd31323988691bed33ef050ac9a04306908a897))
* resolve stream review findings ([a5d6ddc](https://github.com/martinfrancois/java-streams-skill/commit/a5d6ddc794b8e328e5277eb2093b0025ea84c5ca))
* restore public-ready docs and release dispatch ([e1e53e7](https://github.com/martinfrancois/java-streams-skill/commit/e1e53e759ee1a0f9c2edf8f2a0296c7585755fb8))
* restore stream cleanup eval coverage ([0380475](https://github.com/martinfrancois/java-streams-skill/commit/03804759ca2d12e5de9ee4f2fa1fc39ec6a70b76))
* **skill:** prefer direct primitive subtype streams ([ee41d80](https://github.com/martinfrancois/java-streams-skill/commit/ee41d80a0135a34a3a8fa4e15ea1a0d9b7fa9f84))
* **skill:** tighten mutable and null collector hard stops ([3e2f872](https://github.com/martinfrancois/java-streams-skill/commit/3e2f872145ba41eebfd1f270dc371b15821194d0))
* strengthen publish and README checks ([3c7a4b8](https://github.com/martinfrancois/java-streams-skill/commit/3c7a4b812669dcfde3823e4f01a0b651bf93dd1e))
* strengthen teeing and permission guidance ([558e273](https://github.com/martinfrancois/java-streams-skill/commit/558e273009b0547c0678033aea62fa11bcc50046))
* tighten stream audit edge guidance ([cb7337f](https://github.com/martinfrancois/java-streams-skill/commit/cb7337fa9427b69c7298aaa4ec615fd15a6df905))

## Changelog

All notable changes to this project will be documented in this file.

Release Please manages this file after the first public release.
