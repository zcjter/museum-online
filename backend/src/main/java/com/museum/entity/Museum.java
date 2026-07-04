package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "museum")
public class Museum {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false)
    private String name;
    
    private String location;
    
    private String imageUrl;
    
    @Column(columnDefinition = "TEXT")
    private String description;
    
    private String openingHours;
    
    private String contactPhone;
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}