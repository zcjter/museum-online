package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "activity")
public class Activity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false)
    private Long museumId;
    
    @Column(nullable = false)
    private String title;
    
    private String imageUrl;
    
    @Column(columnDefinition = "TEXT")
    private String content;
    
    @Temporal(TemporalType.DATE)
    private Date startTime;
    
    @Temporal(TemporalType.DATE)
    private Date endTime;
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}