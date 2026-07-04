package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "artifact")
public class Artifact {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false)
    private Long museumId;
    
    @Column(nullable = false)
    private String name;
    
    private String imageUrl;
    
    @Column(columnDefinition = "TEXT")
    private String description;
    
    private String era;
    
    private Long categoryId;
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}