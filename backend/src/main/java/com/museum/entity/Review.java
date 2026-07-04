package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "review")
public class Review {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false)
    private Long artifactId;
    
    private Long userId;
    
    private String username;
    
    @Column(nullable = false)
    private String content;
    
    private Integer rating;  // 1-5 stars
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}
