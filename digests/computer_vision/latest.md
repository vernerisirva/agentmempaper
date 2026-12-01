# Latest Paper Scout Digest

Latest daily digest: [2026-12-01](2026-12-01.md).

# Paper Scout Digest - 2026-12-01

## Run Summary

- **Run ID:** 55
- **Candidates fetched:** 100
- **New unique papers:** 99
- **Relevant:** 25
- **Maybe relevant:** 70
- **Irrelevant:** 5
- **Source summary:** openalex: 100, semantic_scholar: 0

## Source Warnings

- arxiv failed for 'object detection': http error for https://export.arxiv.org/api/query?search_query=all%3Aobject+AND+all%3Adetection&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'real-time object detection': http error for https://export.arxiv.org/api/query?search_query=all%3A%22real-time+object+detection%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'YOLO': http error for https://export.arxiv.org/api/query?search_query=all%3A%22YOLO%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'open-vocabulary object detection': http error for https://export.arxiv.org/api/query?search_query=all%3Aopen+AND+all%3Avocabulary+AND+all%3Aobject+AND+all%3Adetection&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'vision transformer': http error for https://export.arxiv.org/api/query?search_query=all%3Avision+AND+all%3Atransformer&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- arxiv failed for 'cs.CV': http error for https://export.arxiv.org/api/query?search_query=cat%3Acs.CV&start=0&max_results=300&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 403: Forbidden
- openalex: incomplete discovery window for 'real-time object detection'; single-page record limit reached.
- openalex: incomplete discovery window for 'YOLO object detector'; single-page record limit reached.
- openalex: incomplete discovery window for 'vision transformer image recognition'; single-page record limit reached.
- openalex: incomplete discovery window for 'image segmentation deep learning'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'real-time object detection'; single-page record limit reached.
- semantic_scholar failed for 'YOLO detector': Semantic Scholar returned HTTP 429 despite an API key, likely because query volume was high. The run continued with other sources.
- semantic_scholar: incomplete discovery window for 'open-vocabulary object detection'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'visual representation learning'; single-page record limit reached.

## Highly Relevant

### [Design and optimization of lightweight deep learning models for real-time object detection on IoT edge devices](https://doi.org/10.1007/s11760-026-05770-z)

- **Authors:** V. Deepa Priya, R Mohan Kumar, Tanishq Soni, Rahul Vadisetty
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** relevant (94/100)
- **Reason:** Studies object-detection architecture, training, or evaluation.
- **Tags:** object-detection, efficient-vision, edge-deployment
- **Abstract summary:** No abstract available.

### [AtomEx: Atomic Explanations of Vision Transformers with Integer Scorecards](https://arxiv.org/abs/2611.37752)

- **Authors:** Magdalena Trędowicz, Łukasz Struski, Arkadiusz Lewicki, Jacek Tabor
- **Date:** 2026-11-27
- **Source:** openalex
- **Relevance:** relevant (93/100)
- **Reason:** Studies semantic, instance, panoptic, or promptable segmentation.
- **Tags:** segmentation, vision-transformer, benchmark
- **Abstract summary:** A visual explanation should make its components understandable and give a simple rule for combining them. Heat maps show where the relevant evidence lies, but not how it combines into a decision. We introduce AtomEx, a method that explains the class decision of a frozen vision transformer using recurring spatial com...

### [CNNs e vision transformers para classificação de nódulos pulmonares em TC com representação 2.5D](https://doi.org/10.59681/2175-4411.v18.iespecial.2026.1801)

- **Authors:** Moisés José Moreira Ribeiro, Pedro Moisés de Sousa
- **Date:** 2026-11-26
- **Source:** openalex
- **Relevance:** relevant (91/100)
- **Reason:** Studies visual backbones or vision-transformer architecture.
- **Tags:** vision-transformer
- **Abstract summary:** Objetivo: Avaliar o impacto de diferentes arquiteturas e otimizadores na classificação binária de nódulos pulmonares em imagens de tomografia computadorizada. Método: Foram comparadas cinco arquiteturas (ResNet-50, ConvNeXt-Tiny, MobileNetV3-Large, ViT-B/16 e Swin-Tiny) a partir de uma representação 2.5D e os otimiz...

## Maybe Relevant

### [Adaptive control of RL-MPC for active suspension systems based on vision recognition](https://doi.org/10.1177/09544070261504866)

- **Authors:** Farong Kou, Fan Yang, Maoyu Wu, Xuexue Feng, Longkai Sun, Mengjiao Zhangsun
- **Date:** 2026-11-29
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** vision-transformer
- **Abstract summary:** To address the adaptability limitations of conventional suspension systems under complex and dynamically varying road conditions, this paper proposes an intelligent suspension control method based on road vision. First, a data acquisition platform is established to collect a road image dataset covering six typical r...

### [Autonomous maritime navigation using semantic segmentation, path planning, and deep reinforcement learning](https://doi.org/10.1016/j.oceaneng.2026.129556)

- **Authors:** Zulfiqar Ali Bhutto, Zuhair Hassan, Kamlesh Kumar Soothar, Hongguang Zhang
- **Date:** 2026-11-28
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** segmentation
- **Abstract summary:** No abstract available.

### [FMG-DETR: Frequency-aware, Modulated-context, and Geometry-enhanced DETR for UAV Small Object Detection](https://doi.org/10.21203/rs.3.rs-10441549/v1)

- **Authors:** Kai Ye, Hongtao Deng, Xun Zhu
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** object-detection, detr, efficient-vision
- **Abstract summary:** Real-time DETR detectors suffer from three bottlenecks in UAV small-object detection: fine-grained feature loss from strided downsampling, feature aliasing in cluttered backgrounds, and missed detections due to score-biased query initialization. To address these, we propose FMG-DETR, an end-to-end real-time architec...

### [Gaussian-Reference Flow Guidance for Object Detection Dataset Distillation](https://arxiv.org/abs/2611.35544)

- **Authors:** Kaixin Deng, Guang Li, Takahiro Ogawa, Miki Haseyama
- **Date:** 2026-11-26
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: synthetic-data or applied use of vision models without a clearly general method contribution.
- **Tags:** object-detection, synthetic-data, benchmark
- **Abstract summary:** Dataset distillation for object detection compresses a large training set into a few annotated synthetic images. Recomposition methods reuse real instances with their exact annotations and achieve strong performance without pixel optimization. However, they limit the distilled appearance to the small fraction of ins...

### [Lightweight and high-performance object detector model for high-density interconnect printed circuit board surface defect detection](https://doi.org/10.1016/j.engappai.2026.116871)

- **Authors:** Yingjie Wang, Wenzhe Chen, Hanqing Shi, Hui Li, Shengnan Shen, Yu Wang
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** object-detection
- **Abstract summary:** No abstract available.

### [Multi-scale spatial attention-based vision transformer architecture for anomalous human behavior recognition for smart surveillance system](https://doi.org/10.1038/s41598-026-82305-z)

- **Authors:** Saba Ramzan, Arfan Jaffar, Muhammad Attique Khan, Sohail Masood Bhatti, Irfan Haider, Mohammed Wasim Bhatt, et al.
- **Date:** 2026-11-29
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** vision-transformer
- **Abstract summary:** Automated recognition of anomalous human behavior in surveillance videos is difficult because abnormal events are rare, occur at widely varying spatial scales, and often differ only subtly from normal activity, so a model must capture fine-grained local cues and global scene context simultaneously. Current CNN-Trans...

### [Poincaré Vision Transformer, a foundational model to analyze Poincaré maps](https://arxiv.org/abs/2611.36115)

- **Authors:** Vittorio Peano
- **Date:** 2026-11-26
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** vision-transformer
- **Abstract summary:** Much of the progress in physics rests on a scientist's ability to extract understanding from a diagnostic plot, yet scientific visualizations remain largely outside the reach of modern vision models. We introduce the Poincaré Vision Transformer, a foundation model trained to extract physical insight from Poincaré ma...

### [Self-Reconstruction Difference Map-based Object Detection Model for Improving Small Object Detection Performance](https://doi.org/10.14801/jkiit.2026.24.11.339)

- **Authors:** Hee-Jo Woo
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** object-detection, efficient-vision
- **Abstract summary:** Transformer-based real-time object detection models exhibit limited performance for small objects in maritime environments due to insufficient spatial feature representation. In this paper, we propose D-FINE-SR, which individually applies Self-Reconstruction to the backbone Low-Level feature map and encoder output a...

### [Siam-FM: Real-Time 3D Object Detection for Coal Gangue Based on LiDAR-Camera Visual Mamba Fusion](https://doi.org/10.21203/rs.3.rs-10546246/v1)

- **Authors:** Xing Su, Wanqi Xu, Yun Chen, Chuanglong Wang, Pan Wang, Hong Zhang
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** object-detection, 3d-vision, efficient-vision, edge-deployment
- **Abstract summary:** With the advancement of intelligent coal mining, coal gangue sorting technology has progressively evolved from traditional manual inspection and photoelectric detection into deep learning-based 2D object detection. However, existing 2D detection methods rely heavily on RGB data, exhibiting poor robustness under hars...

### [SOEP-DETR: Frequency- and Spatial-Enhanced RT-DETR for Real-Time Small Object Detection](https://doi.org/10.3390/sym18122010)

- **Authors:** Xiuyi Guo, Hongbin Liu, Yongze Zhao, Peng Dong
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (55/100)
- **Reason:** Review candidate: applies vision models in a specific domain without a clearly general method contribution.
- **Tags:** object-detection, detr, efficient-vision, edge-deployment
- **Abstract summary:** Small-object detection in unmanned aerial vehicle (UAV) and long-range surveillance imagery is hindered by weak local cues, background clutter, and limited spatial context. This paper presents SOEP-DETR, an RT-DETR-R18-based detector incorporating a Spatial-Omni-Enhanced Perception module. The module recalibrates fe...

### [An Efficient Hybrid Deep Learning Model for Retinal Blood Vessel Segmentation in Fundus Images](https://doi.org/10.21203/rs.3.rs-11017947/v1)

- **Authors:** Piyush Anand, Ajay Shanker Singh, Alok Katiyar
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (51/100)
- **Reason:** Review candidate: vision-related, but the methodological contribution to computer vision is not clear.
- **Tags:** segmentation
- **Abstract summary:** Retinal blood vessel segmentation plays a critical role in the early diagnosis and management of ophthalmic diseases such as diabetic retinopathy and hypertensive retinopathy. Accurate extraction of vascular structures from fundus images remains challenging due to low contrast, illumination variations, and complex v...

### [Microbial cell-adaptive segmentation in quantitative phase imaging](https://doi.org/10.1371/journal.pcbi.1013738)

- **Authors:** Sabrina J. Tuson, Shahla H. Nemati, Alexander B. Alleman, Christopher J. Marx, Andreas E. Vasdekis
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (51/100)
- **Reason:** Review candidate: vision-related, but the methodological contribution to computer vision is not clear.
- **Tags:** segmentation, efficient-vision
- **Abstract summary:** Quantitative phase imaging (QPI) enables label-free microscopy with exceptional signal-to-background contrast and provides direct measurements of key biophysical parameters such as cell mass. Despite these advantages, QPI lacks a modular, accurate, and computationally efficient segmentation method, limiting its use...

### [SnowLane: Lane segmentation for snow covered roads using multi-scale deep learning and image fusion](https://doi.org/10.21203/rs.3.rs-11189755/v1)

- **Authors:** Divianth T R, Jai Akash V, Sai Chetan A V, Lakssan K G, Raghesh Krishnan K*, S Padmavathi
- **Date:** 2026-11-30
- **Source:** openalex
- **Relevance:** maybe (45/100)
- **Reason:** Review candidate: adjacent to computer vision, but no vision method is clearly studied.
- **Tags:** vision-adjacent
- **Abstract summary:** Lane segmentation plays a crucial role in autonomous driving systems. Accurate detection of road boundaries and tyre tracks become extremely challenging in adverse weather conditions, such as snow, fog etc. Conventional computer vision approaches rely on handcrafted features and fail to generalize under complex road...
